# dateinfo-cli

`dateinfo` answers a small scheduling question: for a start date and a day count, which weekday and ISO week does each day fall on? It is handy when lining up cron jobs with calendar weeks.

## What it does

- Parses one start date in `YYYY-MM-DD` form.
- Walks `--range N` consecutive days, starting with the start date.
- Prints the weekday name plus ISO year, week, and weekday.
- `--json` switches to machine-readable output for scripts and cron wrappers.
- Rejects bad dates and ranges below 1 with exit code 2.

## Usage

```sh
python -m dateinfo.cli 2024-02-29 --range 7
```

Sample output:

```text
2024-02-29 Thursday  ISO 2024-W09-4
2024-03-01 Friday    ISO 2024-W09-5
2024-03-02 Saturday  ISO 2024-W09-6
```

JSON mode returns a list of records with `date`, `weekday`, `iso_year`, `iso_week`, and `iso_weekday`.

## Edge cases

- The range is inclusive of the start date; `--range 1` reports one day.
- ISO weeks can differ from calendar weeks near New Year, so the ISO year is printed explicitly.
- Dates are parsed with `datetime.date.fromisoformat`; only full ISO calendar dates are accepted.
- Output is plain text unless `--json` is passed.

## Limits

This is a reporting helper, not a scheduler. It does not read cron files, expand expressions, or account for time zones. All dates are calendar dates with no clock time.

## Tests

```sh
python -m unittest discover -s tests
```
