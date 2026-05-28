'''Command line interface for dateinfo.'''
from __future__ import annotations

import argparse
import json
import sys
from typing import Sequence

from . import __version__
from .model import DateInfo, collect, parse_date


def build_parser() -> argparse.ArgumentParser:
    '''Create the argument parser used by the command.'''
    parser = argparse.ArgumentParser(
        prog='dateinfo',
        description='Report weekday and ISO week details for a date range.',
    )
    parser.add_argument('start', help='start date in YYYY-MM-DD form')
    parser.add_argument(
        '--range',
        dest='days',
        type=int,
        default=1,
        metavar='N',
        help='number of consecutive days to include (default: 1)',
    )
    parser.add_argument(
        '--json',
        action='store_true',
        help='print JSON records instead of text lines',
    )
    parser.add_argument(
        '--version',
        action='version',
        version=f'%(prog)s {__version__}',
    )
    return parser


def render(rows: list[DateInfo], as_json: bool) -> str:
    '''Render rows as text lines or a JSON array.'''
    if as_json:
        return json.dumps([row.to_dict() for row in rows], indent=2)
    return '\n'.join(row.line() for row in rows)


def run(argv: Sequence[str] | None = None) -> int:
    '''Run the CLI and return an exit code.'''
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        start = parse_date(args.start)
        rows = collect(start, args.days)
    except ValueError as exc:
        print(f'dateinfo: {exc}', file=sys.stderr)
        return 2
    output = render(rows, args.json)
    if output:
        print(output)
    return 0


def main() -> None:
    '''Console entry point.'''
    raise SystemExit(run())


if __name__ == '__main__':
    main()
