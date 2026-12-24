import unittest

from shop import catalogue


class CatalogueTests(unittest.TestCase):
    def test_find_returns_the_product(self):
        self.assertEqual(catalogue.find("MUG-01").name, "Winter mug")

    def test_tags_have_no_repeats(self):
        tags = catalogue.tags_for(["MUG-01", "SCF-02"])
        self.assertEqual(len(tags), len(set(tags)))

    def test_tags_for_a_sale_item(self):
        self.assertEqual(catalogue.tags_for(["SCF-02"]), ["gift", "sale"])


if __name__ == "__main__":
    unittest.main()
