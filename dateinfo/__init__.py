'''Tiny date range reporter with weekday and ISO week details.'''
from .model import DateInfo, collect, date_range, parse_date

__version__ = '0.1.0'
__all__ = ['DateInfo', 'collect', 'date_range', 'parse_date', '__version__']
