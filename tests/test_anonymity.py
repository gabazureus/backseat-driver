import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "tools"))
import anonymity  # noqa: E402

RULES = dict(anonymity.GENERIC)


class Generic(unittest.TestCase):
    # The samples are assembled from pieces so that this file does not trip the checker.
    def test_private_things_match(self):
        for label, text in [
            ("home path", "/Use" + "rs/someone/project"),
            ("e-mail address", "someone" + "@" + "company.com"),
            ("e-mail address", "line\\nsomeone" + "@" + "company.com"),
            ("IP address", "203.0" + ".113.7"),
            ("possible secret", "ghp" + "_" + "a" * 30),
            ("money with a currency sign", "A" + "$ 10"),
            ("character outside ASCII", chr(233)),
        ]:
            self.assertTrue(RULES[label].search(text), label)

    def test_ordinary_things_do_not(self):
        for label, text in [
            ("e-mail address", "\\n@contextlib.contextmanager"),
            ("e-mail address", "a@example.com"),
            ("IP address", "Section 6.1.2.1"),
            ("IP address", "127.0.0.1"),
            ("home path", "/home/runner/work"),
        ]:
            self.assertFalse(RULES[label].search(text), text)

    def test_private_terms_are_whole_words(self):
        import tempfile
        with tempfile.NamedTemporaryFile("w", suffix=".txt") as f:
            f.write("# comment\nAcme\nre:foo\\d+\n")
            f.flush()
            rules = anonymity.load_terms(pathlib.Path(f.name))
        self.assertEqual(len(rules), 2)
        self.assertTrue(rules[0][1].search("the ACME plan"))
        self.assertFalse(rules[0][1].search("acmeology"))
        self.assertTrue(rules[1][1].search("foo12"))


if __name__ == "__main__":
    unittest.main()
