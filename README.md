# sortwords-cli

Sort newline-delimited words by length, then alphabetically. Ties are stable.

## Quick start

Given `words.txt`:

```text
pear
fig
apple
kiwi
```

Run:

```console
python sortwords.py words.txt
```

Output:

```text
fig
kiwi
pear
apple
```

Use `--reverse` for descending order:

```console
python sortwords.py words.txt --reverse
```

```text
apple
pear
kiwi
fig
```

## Input format

- One word per line.
- Leading and trailing whitespace is stripped.
- Empty lines are ignored.
- Duplicate words are preserved.
- Use `-` or omit the path to read standard input.

## How it works

The key is `(len(word), word)`. Python's sort is stable, so words with the
same length and spelling keep their original relative order. With
`--reverse`, both parts of the key are reversed.

## Options

| Option | Meaning |
| --- | --- |
| `path` | Input file; `-` reads standard input. |
| `--reverse` | Sort by descending length, then descending spelling. |
| `--json` | Emit a JSON object with count and words. |
| `--help` | Show the argparse help text. |

## Examples

Read a file and request JSON:

```console
python sortwords.py words.txt --json
```

The JSON mode returns a `count` field and a `words` array in sorted order.

## Development and tests

The project uses only the Python standard library.

```console
python -m unittest discover -s tests -v
```

The implementation lives in `sortwords.py`; notes on the ordering relation
and test matrix are in `docs/design-notes.md`.

## Limitations and license

The sorter is line-oriented and does not tokenize prose. It does not
normalize case or Unicode beyond Python's default string comparison.
Released under the MIT license; see `LICENSE`.
