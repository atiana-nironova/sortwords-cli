#!/usr/bin/env python3
'''Sort words by length and alphabetical order.

The sorter is intentionally small: it reads newline-delimited words,
removes blank lines, and applies a two-part key. Python's sort is stable,
so duplicate words keep their original relative order when both parts of
the key compare equal.

This module is the reference implementation for the sortwords CLI.
'''

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Iterable, Sequence


def read_words(text: str) -> list[str]:
    '''Return non-empty, stripped lines from text.'''
    words: list[str] = []
    for raw_line in text.splitlines():
        word = raw_line.strip()
        if word:
            words.append(word)
    return words


def sort_key(word: str) -> tuple[int, str]:
    '''Return the documented ordering key for one word.'''
    return (len(word), word)


def sort_words(words: Iterable[str], reverse: bool = False) -> list[str]:
    '''Sort words by length then alphabetically.

    Ties on both key components are left in input order because the
    underlying Python sort is stable. With reverse=True the primary and
    secondary ordering both reverse, while equal keys stay stable.
    '''
    return sorted(words, key=sort_key, reverse=reverse)


def format_lines(words: Sequence[str]) -> str:
    '''Format one word per line, including a trailing newline.'''
    if not words:
        return ''
    return '\n'.join(words) + '\n'


def format_json(words: Sequence[str]) -> str:
    '''Format words as a small JSON document.'''
    payload = {
        'count': len(words),
        'words': list(words),
    }
    return json.dumps(payload, indent=2) + '\n'


def build_parser() -> argparse.ArgumentParser:
    '''Create the command-line parser.'''
    parser = argparse.ArgumentParser(
        prog='sortwords',
        description='Sort newline-delimited words by length then alphabetically.',
    )
    parser.add_argument(
        'path',
        nargs='?',
        default='-',
        help='input file path, or - to read from standard input',
    )
    parser.add_argument(
        '--reverse',
        action='store_true',
        help='sort by descending length then descending alphabetical order',
    )
    parser.add_argument(
        '--json',
        action='store_true',
        help='emit a JSON object instead of plain lines',
    )
    return parser


def load_text(path: str) -> str:
    '''Read text from a file path or standard input.'''
    if path == '-':
        return sys.stdin.read()
    return Path(path).read_text(encoding='utf-8')


def main(argv: Sequence[str] | None = None) -> int:
    '''Run the command-line interface.'''
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        text = load_text(args.path)
    except OSError as exc:
        parser.exit(2, f'sortwords: cannot read {args.path}: {exc}\n')

    words = read_words(text)
    ordered = sort_words(words, reverse=args.reverse)
    output = format_json(ordered) if args.json else format_lines(ordered)
    sys.stdout.write(output)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
