import unittest

from textkit.slug import slugify


class SlugTests(unittest.TestCase):
    def test_words(self):
        self.assertEqual(slugify("Hello, World"), "hello-world")

    def test_digits(self):
        self.assertEqual(slugify("v2 release"), "v2-release")

    def test_punctuation_only_returns_empty_string(self):
        # Regression test for issue #1: slugify("!!!") raised IndexError
        self.assertEqual(slugify("!!!"), "")

    def test_empty_string_returns_empty_string(self):
        self.assertEqual(slugify(""), "")


if __name__ == "__main__":
    unittest.main()
