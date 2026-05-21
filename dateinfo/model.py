'''Date range helpers for the dateinfo command.'''
from __future__ import annotations

from dataclasses import dataclass
from datetime import date, timedelta
from typing import Iterator

WEEKDAY_NAMES = (
    'Monday',
    'Tuesday',
    'Wednesday',
    'Thursday',
    'Friday',
    'Saturday',
    'Sunday',
)


@dataclass(frozen=True)
class DateInfo:
    '''Weekday and ISO week details for one calendar date.'''

    value: date
    weekday: str
    iso_year: int
    iso_week: int
    iso_weekday: int

    @classmethod
    def from_date(cls, value: date) -> 'DateInfo':
        '''Build a record from a plain date.'''
        iso = value.isocalendar()
        return cls(
            value=value,
            weekday=WEEKDAY_NAMES[value.weekday()],
            iso_year=iso.year,
            iso_week=iso.week,
            iso_weekday=iso.weekday,
        )

    def to_dict(self) -> dict[str, object]:
        '''Return a JSON-friendly mapping.'''
        return {
            'date': self.value.isoformat(),
            'weekday': self.weekday,
            'iso_year': self.iso_year,
            'iso_week': self.iso_week,
            'iso_weekday': self.iso_weekday,
        }

    def line(self) -> str:
        '''Render the compact text line used by the CLI.'''
        return (
            f'{self.value.isoformat()} {self.weekday:<9} '
            f'ISO {self.iso_year}-W{self.iso_week:02d}-{self.iso_weekday}'
        )


def parse_date(text: str) -> date:
    '''Parse a YYYY-MM-DD date or raise a helpful ValueError.'''
    try:
        return date.fromisoformat(text)
    except ValueError as exc:
        raise ValueError(f'bad date {text!r}; expected YYYY-MM-DD') from exc


def date_range(start: date, days: int) -> Iterator[date]:
    '''Yield consecutive dates beginning at start.'''
    if days < 1:
        raise ValueError('range must be at least 1')
    for offset in range(days):
        yield start + timedelta(days=offset)


def collect(start: date, days: int) -> list[DateInfo]:
    '''Return DateInfo records for a consecutive range.'''
    return [DateInfo.from_date(current) for current in date_range(start, days)]
