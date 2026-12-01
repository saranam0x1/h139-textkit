import unittest

from textkit.slug import slugify


class SlugTests(unittest.TestCase):
    def test_words(self):
        self.assertEqual(slugify("Hello, World"), "hello-world")

    def test_digits(self):
        self.assertEqual(slugify("v2 release"), "v2-release")


if __name__ == "__main__":
    unittest.main()
