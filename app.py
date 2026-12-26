"""Server Log Incident Summarizer - AI-35"""
from __future__ import annotations
import os, re
from pathlib import Path
from typing import Any
import pandas as pd
try:
    import streamlit as st
except ImportError:  # Allows core logic tests to run without the UI package installed.
    st = None
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

REQUIRED_COLUMNS = ["timestamp", "service", "level", "status_code", "response_ms", "message"]
DEFAULT_SPIKE_MULTIPLIER = 2.0


def mask_sensitive(text: Any) -> tuple[str, int]:
    """Mask IPs, email addresses and token-like strings; return masked text and count."""
    value = str(text)
    patterns = [
        (r"\b(?:\d{1,3}\.){3}\d{1,3}\b", "[REDACTED_IP]"),
        (r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b", "[REDACTED_EMAIL]"),
        (r"\b(?:sk-[A-Za-z0-9_-]{12,}|gh[pousr]_[A-Za-z0-9]{12,}|Bearer\s+[A-Za-z0-9._~+/=-]{12,}|api[_-]?key\s*[:=]\s*[A-Za-z0-9_-]{8,})\b", "[REDACTED_TOKEN]"),
    ]
    count = 0
    for pattern, replacement in patterns:
        value, n = re.subn(pattern, replacement, value, flags=re.IGNORECASE)
        count += n
    return value, count


def validate_logs(df: pd.DataFrame) -> pd.DataFrame:
    if df is None or df.empty:
        raise ValueError("The uploaded CSV is empty. Please upload a CSV containing log rows.")
    missing = [c for c in REQUIRED_COLUMNS if c not in df.columns]
    if missing:
        raise ValueError("Missing required column(s): " + ", ".join(missing))
    out = df[REQUIRED_COLUMNS].copy()
    out["timestamp"] = pd.to_datetime(out["timestamp"], errors="coerce", utc=True)
    out["service"] = out["service"].fillna("unknown").astype(str).str.strip()
    out["level"] = out["level"].fillna("").astype(str).str.upper().str.strip()
    out["status_code"] = pd.to_numeric(out["status_code"], errors="coerce")
    out["response_ms"] = pd.to_numeric(out["response_ms"], errors="coerce")
    out["message"] = out["message"].fillna("").astype(str)
    out = out.dropna(subset=["timestamp"])
    if out.empty:
        raise ValueError("No valid timestamps were found in the CSV.")
    return out.sort_values("timestamp").reset_index(drop=True)


def group_error_messages(errors: pd.DataFrame) -> pd.DataFrame:
    """Group similar messages using a privacy-safe, simple normalization."""
    if errors.empty:
        return pd.DataFrame(columns=["service", "message_pattern", "count", "sample"])
    work = errors.copy()
    def normalize(msg: str) -> str:
        msg, _ = mask_sensitive(msg)
        msg = re.sub(r"\b\d+\b", "<N>", msg)
        msg = re.sub(r"\s+", " ", msg).strip()
        return msg[:240]
    work["message_pattern"] = work["message"].map(normalize)
    grouped = (work.groupby(["service", "message_pattern"], dropna=False)
               .agg(count=("message", "size"), sample=("message", "first"))
               .reset_index().sort_values("count", ascending=False))
    return grouped


def detect_spikes(
    errors: pd.DataFrame,
    multiplier: float = DEFAULT_SPIKE_MULTIPLIER,
    observation_df: pd.DataFrame | None = None,
) -> pd.DataFrame:
    """Detect busy 15-minute ERROR windows against the full observation period.

    ``observation_df`` should contain all validated log rows. Using the full log
    range is important: time windows with zero errors must be part of the
    baseline, otherwise a service that errors only during a short burst can
    appear to have a constant error rate.
    """
    cols = ["service", "window", "error_count", "baseline", "is_spike"]
    if errors.empty:
        return pd.DataFrame(columns=cols)
    if multiplier <= 1:
        raise ValueError("Spike multiplier must be greater than 1.")

    work = errors[["timestamp", "service"]].copy()
    work["timestamp"] = pd.to_datetime(work["timestamp"], errors="coerce", utc=True)
    work["service"] = work["service"].fillna("unknown").astype(str).str.strip()
    work = work.dropna(subset=["timestamp"])
    if work.empty:
        return pd.DataFrame(columns=cols)

    # Use the complete uploaded-log time range, not only the first and last
    # ERROR for each service. This inserts zero-count buckets in quiet periods.
    if observation_df is not None and not observation_df.empty and "timestamp" in observation_df:
        observed_times = pd.to_datetime(observation_df["timestamp"], errors="coerce", utc=True).dropna()
    else:
        observed_times = work["timestamp"]
    if observed_times.empty:
        observed_times = work["timestamp"]

    start = observed_times.min().floor("15min")
    end = observed_times.max().floor("15min")
    all_windows = pd.date_range(start=start, end=end, freq="15min", tz="UTC")

    rows: list[dict[str, Any]] = []
    for service in sorted(work["service"].unique()):
        service_errors = work.loc[work["service"].eq(service)]
        counts = (
            service_errors.set_index("timestamp")
            .resample("15min")
            .size()
            .reindex(all_windows, fill_value=0)
            .astype(int)
        )
        baseline = float(counts.mean()) if len(counts) else 0.0
        for window, count in counts.items():
            # Require at least two errors in a bucket to avoid flagging a lone
            # isolated ERROR merely because the overall average is very low.
            is_spike = (
                baseline > 0
                and int(count) >= 2
                and int(count) >= baseline * multiplier
                and int(count) > baseline
            )
            rows.append({
                "service": service,
                "window": window,
                "error_count": int(count),
                "baseline": baseline,
                "is_spike": bool(is_spike),
            })

    return pd.DataFrame(rows, columns=cols)


def build_ai_context(errors: pd.DataFrame, grouped: pd.DataFrame, spikes: pd.DataFrame, max_lines: int = 20) -> tuple[str, int]:
    """Build compact AI context. Never include more than max_lines sampled raw messages."""
    safe_errors = errors.sort_values("timestamp").tail(max_lines).copy()
    lines, masked_total = [], 0
    for row in safe_errors.itertuples(index=False):
        msg, n = mask_sensitive(row.message)
        masked_total += n
        lines.append(f"{row.timestamp.isoformat()} | {row.service} | HTTP {row.status_code} | {row.response_ms} ms | {msg[:300]}")
    group_summary = grouped.head(10)[["service", "message_pattern", "count"]].to_dict("records") if not grouped.empty else []
    spike_summary = spikes[spikes["is_spike"]].head(20).copy() if not spikes.empty else pd.DataFrame()
    if not spike_summary.empty:
        spike_summary["window"] = spike_summary["window"].astype(str)
    context = ("GROUPED_ERROR_COUNTS (computed by pandas):\n" + str(group_summary) +
               "\nSPIKES (computed by pandas; up to 20 detected windows):\n" +
               (spike_summary.to_string(index=False) if not spike_summary.empty else "No spike windows detected.") +
               "\nSAMPLED_REDACTED_ERROR_LINES (maximum 20):\n" + "\n".join(lines))
    return context, masked_total


def make_prompt(context: str) -> str:
    return f"""You are an incident-response assistant. Analyze only the supplied aggregate data and sampled, redacted log lines. Do not claim a cause is proven. Clearly label every possible cause as a HYPOTHESIS. Do not invent facts. If evidence is insufficient, say so. If SPIKES lists detected windows, explicitly explain each listed window using its service, UTC time, error count, and baseline. Treat possible reasons as hypotheses, not proven causes. If no spikes are listed, say that none were detected by the configured rule. Return Markdown using exactly these headings:
# Incident Summary
## What happened
## When it happened
## Affected service(s)
## Customer / system impact
## Evidence
## Likely causes to investigate (HYPOTHESES)
## Recommended next actions
## Unknowns and limitations

{context}"""


def call_groq(prompt: str, api_key: str, model: str = "openai/gpt-oss-120b") -> str:
    try:
        from groq import Groq
        client = Groq(api_key=api_key)
        result = client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.2,
            max_tokens=1400,
        )
        content = result.choices[0].message.content
        if not content or not content.strip():
            raise ValueError("Groq returned an empty response.")
        return content.strip()
    except ImportError as exc:
        raise RuntimeError("Groq package is missing. Install requirements.txt.") from exc
    except Exception as exc:
        raise RuntimeError(f"Groq API request failed: {exc}") from exc


def create_report(
    ai_text: str,
    total_rows: int,
    error_rows: int,
    masked_count: int,
    spike_count: int,
    spikes: pd.DataFrame | None = None,
) -> str:
    """Create the Markdown report and include the measured spike windows."""
    lines = [
        "# Server Log Post-Incident Report\n\n" + ai_text.strip(),
        "\n\n---\n## Analysis metadata",
        f"- Total log rows analyzed: {total_rows}",
        f"- ERROR rows: {error_rows}",
        f"- Detected spike windows: {spike_count}",
        f"- Sensitive values masked before API call: {masked_count}",
        "- AI input limit: maximum 20 sampled error lines",
        "\n## Detected spike windows",
    ]
    flagged = (
        spikes.loc[spikes["is_spike"]].copy()
        if spikes is not None and not spikes.empty and "is_spike" in spikes
        else pd.DataFrame()
    )
    if flagged.empty:
        lines.append("No spike windows were detected using the configured threshold.")
    else:
        lines.append("| Service | Window (UTC) | ERROR count | Service baseline per 15 min |")
        lines.append("|---|---|---:|---:|")
        for row in flagged.itertuples(index=False):
            window = pd.Timestamp(row.window).strftime("%Y-%m-%d %H:%M")
            lines.append(f"| {row.service} | {window} | {int(row.error_count)} | {float(row.baseline):.3f} |")
    return "\n".join(lines) + "\n"


if __name__ == "__main__" and st is not None:
    st.set_page_config(page_title="Server Log Incident Summarizer", page_icon="🛠️", layout="wide")
    st.title("🛠️ Server Log Incident Summarizer")
    st.caption("AI-35 · Streamlit + Pandas + Groq API | Upload logs, detect spikes and prepare an incident report.")
    with st.sidebar:
        st.header("Settings")
        multiplier = st.number_input("Spike threshold (× service average)", min_value=1.1, max_value=10.0, value=2.0, step=0.1)
        model = st.text_input("Groq model", value="openai/gpt-oss-120b")
        st.info("Only up to 20 sampled ERROR lines are sent to Groq. IPs, emails and tokens are masked first.")

    uploaded = st.file_uploader("Upload server_logs.csv", type=["csv"])
    if uploaded is None:
        sample_path = Path(__file__).parent / "data" / "server_logs.csv"
        st.info("Upload a CSV to begin, or use the included sample dataset.")
        if sample_path.exists() and st.button("Load included sample CSV"):
            st.session_state["sample_requested"] = True
        if st.session_state.get("sample_requested"):
            df_raw = pd.read_csv(sample_path)
        else:
            st.stop()
    else:
        try:
            df_raw = pd.read_csv(uploaded)
        except Exception as exc:
            st.error(f"Could not read CSV: {exc}")
            st.stop()

    try:
        df = validate_logs(df_raw)
    except ValueError as exc:
        st.error(str(exc))
        st.stop()

    st.subheader("Log preview")
    st.dataframe(df.head(20), use_container_width=True)
    errors = df[df["level"].eq("ERROR")].copy()
    grouped = group_error_messages(errors)
    # Pass all logs so zero-error windows are included in each service baseline.
    spikes = detect_spikes(errors, multiplier, observation_df=df)

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total log rows", f"{len(df):,}")
    c2.metric("ERROR rows", f"{len(errors):,}")
    c3.metric("Services", f"{df['service'].nunique():,}")
    c4.metric("Spike windows", f"{int(spikes['is_spike'].sum()):,}")

    st.subheader("Error counts per 15 minutes")
    if spikes.empty:
        st.info("No ERROR rows were found, so there is no error timeline.")
    else:
        chart_data = spikes.pivot_table(index="window", columns="service", values="error_count", aggfunc="sum").fillna(0)
        st.line_chart(chart_data)
        flagged = spikes[spikes["is_spike"]]
        if flagged.empty:
            st.success("No spike windows detected using the selected threshold.")
        else:
            st.warning("Potential spike windows detected. Review the table below.")
            st.dataframe(flagged, use_container_width=True)

    st.subheader("Grouped error messages")
    if grouped.empty:
        st.info("No ERROR messages to group.")
    else:
        st.dataframe(grouped, use_container_width=True)

    st.subheader("Incident report")
    api_key = None
    try:
        api_key = st.secrets.get("GROQ_API_KEY")
    except Exception:
        api_key = None
    api_key = api_key or os.getenv("GROQ_API_KEY")
    if st.button("Generate incident report", type="primary"):
        if errors.empty:
            st.warning("No ERROR rows were found. No AI incident report is needed.")
        elif not api_key:
            st.error("Groq API key not found. Add GROQ_API_KEY to .env locally or Streamlit App Secrets after deployment.")
        else:
            context, masked_count = build_ai_context(errors, grouped, spikes, max_lines=20)
            prompt = make_prompt(context)
            # Safety guard: the AI context contains at most 20 sampled raw error lines.
            try:
                with st.spinner("Generating incident report with Groq..."):
                    ai_text = call_groq(prompt, api_key, model)
                report = create_report(
                    ai_text,
                    len(df),
                    len(errors),
                    masked_count,
                    int(spikes["is_spike"].sum()),
                    spikes=spikes,
                )
                st.session_state["incident_report"] = report
                st.session_state["masked_count"] = masked_count
            except Exception as exc:
                st.error(str(exc))

    if st.session_state.get("incident_report"):
        st.markdown(st.session_state["incident_report"])
        st.caption(f"Sensitive values masked before API call: {st.session_state.get('masked_count', 0)}")
        st.download_button("Download incident report (.md)", data=st.session_state["incident_report"], file_name="incident_report.md", mime="text/markdown")
