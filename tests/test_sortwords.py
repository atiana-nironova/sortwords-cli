import io
import json
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest import mock

import sortwords


class ReadWordsTests(unittest.TestCase):
    def test_strips_whitespace(self):
        self.assertEqual(sortwords.read_words('  pear\nfig  \n'), ['pear', 'fig'])

    def test_ignores_blank_lines(self):
        self.assertEqual(sortwords.read_words('\n\nalpha\n\n beta \n'), ['alpha', 'beta'])

    def test_keeps_duplicates(self):
        self.assertEqual(sortwords.read_words('kiwi\nkiwi\n'), ['kiwi', 'kiwi'])


class SortWordsTests(unittest.TestCase):
    def test_length_before_alphabet(self):
        words = ['pear', 'fig', 'apple', 'kiwi']
        self.assertEqual(sortwords.sort_words(words), ['fig', 'kiwi', 'pear', 'apple'])

    def test_alphabet_within_same_length(self):
        words = ['bb', 'aa', 'cc']
        self.assertEqual(sortwords.sort_words(words), ['aa', 'bb', 'cc'])

    def test_reverse_order(self):
        words = ['pear', 'fig', 'apple', 'kiwi']
        self.assertEqual(
            sortwords.sort_words(words, reverse=True),
            ['apple', 'pear', 'kiwi', 'fig'],
        )

    def test_empty_input(self):
        self.assertEqual(sortwords.sort_words([]), [])


class FormatTests(unittest.TestCase):
    def test_lines_have_trailing_newline(self):
        self.assertEqual(sortwords.format_lines(['a', 'bb']), 'a\nbb\n')

    def test_empty_lines(self):
        self.assertEqual(sortwords.format_lines([]), '')

    def test_json_payload(self):
        payload = json.loads(sortwords.format_json(['a', 'bb']))
        self.assertEqual(payload, {'count': 2, 'words': ['a', 'bb']})


class CliTests(unittest.TestCase):
    def _write_words(self, text):
        handle = tempfile.NamedTemporaryFile('w', encoding='utf-8', delete=False)
        handle.write(text)
        handle.close()
        self.addCleanup(Path(handle.name).unlink, missing_ok=True)
        return handle.name

    def test_main_reads_file(self):
        path = self._write_words('pear\nfig\napple\n')
        out = io.StringIO()
        with redirect_stdout(out):
            code = sortwords.main([path])
        self.assertEqual(code, 0)
        self.assertEqual(out.getvalue(), 'fig\npear\napple\n')

    def test_main_json_flag(self):
        path = self._write_words('bb\na\n')
        out = io.StringIO()
        with redirect_stdout(out):
            code = sortwords.main([path, '--json'])
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(out.getvalue()), {'count': 2, 'words': ['a', 'bb']})

    def test_main_reads_stdin(self):
        out = io.StringIO()
        with mock.patch('sys.stdin', io.StringIO('bb\na\n')):
            with redirect_stdout(out):
                code = sortwords.main(['-'])
        self.assertEqual(code, 0)
        self.assertEqual(out.getvalue(), 'a\nbb\n')

    def test_main_missing_file_exits_two(self):
        err = io.StringIO()
        with redirect_stderr(err):
            with self.assertRaises(SystemExit) as raised:
                sortwords.main(['does-not-exist.txt'])
        self.assertEqual(raised.exception.code, 2)
        self.assertIn('cannot read', err.getvalue())


if __name__ == '__main__':
    unittest.main()
