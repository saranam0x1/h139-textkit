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

    def test_accented_letters_are_transliterated(self):
        # Regression test for issue #4: accented letters were dropped instead
        # of being mapped to their ASCII base.
        self.assertEqual(slugify("Résumé"), "resume")

    def test_accented_mixed_with_ascii(self):
        self.assertEqual(slugify("café au lait"), "cafe-au-lait")


if __name__ == "__main__":
    unittest.main()
