# Design notes: word ordering

## Problem statement

`sortwords` reads newline-delimited words and orders them by increasing
length. Words of equal length are ordered alphabetically. The command is
intended for small word lists, fixture data, and interactive checks.

## Ordering relation

For a word `w`, define the key:

```text
K(w) = (len(w), w)
```

The output is sorted by `K` using Python's lexicographic tuple comparison.
The first component groups short words before long words. The second
component breaks ties with ordinary string comparison.

## Stability

Python's list sort is stable. If two entries compare equal under `K`, they
retain their input order. This matters for duplicate words and for future
extensions that might attach metadata to each line. With `--reverse`, the
same key is passed to `sorted(..., reverse=True)`; stability is preserved
for equal keys.

## Complexity

- Reading input: O(total characters).
- Sorting: O(n log n) comparisons in the average and worst case.
- Memory: O(n) for the word list and the sorted output list.

## CLI contract

- `path` is optional and defaults to `-`, meaning standard input.
- `--reverse` changes both key components to descending order.
- `--json` writes a JSON object with `count` and `words`.
- Missing or unreadable files exit with status 2 and an error on stderr.

## Test matrix

| Area | Cases |
| --- | --- |
| Reading | blank lines, surrounding whitespace, duplicates |
| Ordering | length first, alphabet within length, empty input |
| Reverse | descending length, descending spelling |
| Output | line formatting, JSON shape |
| CLI | file input, stdin, missing file |

## Limits

The tool is line-oriented. It does not tokenize sentences, fold case, or
normalize Unicode beyond Python's built-in string comparison. Those choices
keep the implementation predictable and easy to test.
