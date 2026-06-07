import io
import json
import unittest
from contextlib import redirect_stderr, redirect_stdout
from datetime import date

from dateinfo.cli import run
from dateinfo.model import DateInfo, collect, date_range, parse_date


class ModelTests(unittest.TestCase):
    def test_parse_date_accepts_iso_date(self):
        self.assertEqual(parse_date('2024-02-29'), date(2024, 2, 29))

    def test_parse_date_rejects_other_formats(self):
        with self.assertRaisesRegex(ValueError, 'expected YYYY-MM-DD'):
            parse_date('29/02/2024')

    def test_date_range_includes_start_and_count(self):
        days = list(date_range(date(2024, 2, 29), 3))
        self.assertEqual(
            days,
            [date(2024, 2, 29), date(2024, 3, 1), date(2024, 3, 2)],
        )

    def test_date_range_rejects_zero(self):
        with self.assertRaisesRegex(ValueError, 'at least 1'):
            list(date_range(date(2024, 2, 29), 0))

    def test_leap_day_iso_details(self):
        info = DateInfo.from_date(date(2024, 2, 29))
        self.assertEqual(info.weekday, 'Thursday')
        self.assertEqual((info.iso_year, info.iso_week, info.iso_weekday), (2024, 9, 4))
        self.assertEqual(info.line(), '2024-02-29 Thursday  ISO 2024-W09-4')

    def test_collect_returns_one_record_per_day(self):
        rows = collect(date(2024, 12, 30), 3)
        self.assertEqual(
            [row.value for row in rows],
            [date(2024, 12, 30), date(2024, 12, 31), date(2025, 1, 1)],
        )
        self.assertEqual(rows[0].iso_year, 2025)
        self.assertEqual(rows[0].iso_week, 1)
        self.assertEqual(rows[2].iso_year, 2025)


class CliTests(unittest.TestCase):
    def test_text_output_for_single_day(self):
        out = io.StringIO()
        with redirect_stdout(out):
            code = run(['2024-02-29'])
        self.assertEqual(code, 0)
        self.assertIn('2024-02-29 Thursday', out.getvalue())

    def test_json_output_is_machine_readable(self):
        out = io.StringIO()
        with redirect_stdout(out):
            code = run(['2024-02-29', '--range', '2', '--json'])
        self.assertEqual(code, 0)
        payload = json.loads(out.getvalue())
        self.assertEqual(len(payload), 2)
        self.assertEqual(payload[0]['date'], '2024-02-29')
        self.assertEqual(payload[1]['weekday'], 'Friday')

    def test_bad_date_returns_exit_two(self):
        err = io.StringIO()
        with redirect_stderr(err):
            code = run(['2024-02-30'])
        self.assertEqual(code, 2)
        self.assertIn('bad date', err.getvalue())

    def test_zero_range_returns_exit_two(self):
        err = io.StringIO()
        with redirect_stderr(err):
            code = run(['2024-02-29', '--range', '0'])
        self.assertEqual(code, 2)
        self.assertIn('range must be at least 1', err.getvalue())


if __name__ == '__main__':
    unittest.main()
