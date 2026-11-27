
import unittest

from product_list import display_products, products


class TestProductList(unittest.TestCase):

    # Test 1: Validar que los productos se puedan mostrar
    def test_products_can_be_displayed(self):
        result = display_products(products)

        self.assertEqual(len(result), 3)
        self.assertIn("iPhone 13", result[0])
        self.assertIn("Samsung Galaxy S21", result[1])
        self.assertIn("Google Pixel 6", result[2])

    # Test 2: Validar que no se muestre información
    # cuando el listado está vacío
    def test_empty_product_list(self):
        result = display_products([])

        self.assertEqual(result, [])
        self.assertEqual(len(result), 0)


if __name__ == "__main__":
    unittest.main()
