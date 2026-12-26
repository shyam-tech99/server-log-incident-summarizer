import sys
import unittest
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import app

class AppTests(unittest.TestCase):
    def sample(self):
        return pd.DataFrame([
            ['2026-12-18T09:00:00Z','payments','INFO',200,100,'ok'],
            ['2026-12-18T09:01:00Z','payments','ERROR',500,900,'timeout 123'],
            ['2026-12-18T09:02:00Z','payments','ERROR',502,950,'timeout 456'],
            ['2026-12-18T09:16:00Z','payments','INFO',200,110,'ok'],
        ], columns=app.REQUIRED_COLUMNS)

    def test_valid_csv(self):
        result = app.validate_logs(self.sample())
        self.assertEqual(len(result), 4)
        self.assertTrue(str(result.timestamp.dtype).startswith('datetime64'))

    def test_empty_dataframe(self):
        with self.assertRaisesRegex(ValueError, 'empty'):
            app.validate_logs(pd.DataFrame())

    def test_missing_column(self):
        with self.assertRaisesRegex(ValueError, 'message'):
            app.validate_logs(self.sample().drop(columns=['message']))

    def test_invalid_timestamps(self):
        df = self.sample(); df['timestamp'] = 'not-a-date'
        with self.assertRaisesRegex(ValueError, 'valid timestamps'):
            app.validate_logs(df)

    def test_mask_sensitive(self):
        text, count = app.mask_sensitive('from 192.168.1.2 user@test.com sk-abcdefghijklmnop')
        self.assertEqual(count, 3)
        self.assertNotIn('192.168.1.2', text)
        self.assertNotIn('user@test.com', text)

    def test_group_messages(self):
        df = app.validate_logs(self.sample())
        grouped = app.group_error_messages(df[df.level == 'ERROR'])
        self.assertEqual(int(grouped.iloc[0]['count']), 2)

    def test_no_errors_has_no_spikes(self):
        df = app.validate_logs(self.sample())
        result = app.detect_spikes(df[df.level == 'ERROR'].iloc[0:0], observation_df=df)
        self.assertTrue(result.empty)

    def test_spike_detection(self):
        rows=[]
        for minute in [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29]:
            rows.append([f'2026-12-18T09:{minute:02d}:00Z','payments','INFO',200,100,'ok'])
        for minute in [2,4,6,8]:
            rows.append([f'2026-12-18T09:{minute:02d}:30Z','payments','ERROR',500,900,'failed'])
        df=app.validate_logs(pd.DataFrame(rows,columns=app.REQUIRED_COLUMNS))
        spikes=app.detect_spikes(df[df.level=='ERROR'], observation_df=df)
        self.assertTrue(spikes.is_spike.any())

    def test_context_max_20_lines(self):
        df = app.validate_logs(self.sample())
        errors = pd.concat([df[df.level=='ERROR']]*15, ignore_index=True)
        grouped = app.group_error_messages(errors)
        context, _ = app.build_ai_context(errors, grouped, pd.DataFrame(), max_lines=20)
        self.assertEqual(context.count('HTTP '), 20)

    def test_prompt_contains_safety_headings(self):
        prompt=app.make_prompt('example evidence')
        self.assertIn('HYPOTHESES',prompt)
        self.assertIn('Unknowns and limitations',prompt)

    def test_sample_dataset_present_and_valid(self):
        data=pd.read_csv(ROOT/'data'/'server_logs.csv')
        clean=app.validate_logs(data)
        self.assertGreater(len(clean),0)

if __name__ == '__main__':
    unittest.main()
