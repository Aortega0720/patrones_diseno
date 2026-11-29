import json
import os
import tempfile
import unittest

from services.category_service import (
    CategoryAlreadyExistsError,
    CategoryNotFoundError,
    CategoryService,
)
from services.favorite_service import FavoriteService
from services.product_service import ProductService
from utils.repository_factory import RepositoryFactory


class ServiceTests(unittest.TestCase):
    def setUp(self):
        self.temporary_directory = tempfile.TemporaryDirectory()
        self.data_file_path = os.path.join(self.temporary_directory.name, 'db.json')
        self.initial_data = {
            'products': [
                {'id': 1, 'name': 'T-Shirt', 'category': 'men', 'price': 20.99},
                {'id': 3, 'name': 'Dress', 'category': 'women', 'price': 45.99},
            ],
            'categories': [{'id': 1, 'name': 'men'}, {'id': 2, 'name': 'women'}],
            'favorites': [{'user_id': 1, 'product_id': 1}],
        }
        with open(self.data_file_path, 'w') as json_file:
            json.dump(self.initial_data, json_file)

        factory = RepositoryFactory(self.data_file_path)
        self.product_service = ProductService(factory.create_product_repository())
        self.category_service = CategoryService(factory.create_category_repository())
        self.favorite_service = FavoriteService(factory.create_favorite_repository())

    def tearDown(self):
        self.temporary_directory.cleanup()

    def read_data(self):
        with open(self.data_file_path, 'r') as json_file:
            return json.load(json_file)

    def test_product_service_filters_and_assigns_next_id(self):
        filtered_products = self.product_service.get_all('MEN')
        created_product = self.product_service.create('Hat', 'accessories', 9.99)

        self.assertEqual(len(filtered_products), 1)
        self.assertEqual(created_product['id'], 4)
        self.assertEqual(self.read_data()['products'][-1], created_product)

    def test_category_service_rejects_duplicate_and_creates_category(self):
        with self.assertRaises(CategoryAlreadyExistsError):
            self.category_service.create('men')

        created_category = self.category_service.create('kids')

        self.assertEqual(created_category, {'id': 3, 'name': 'kids'})
        self.assertEqual(self.read_data()['categories'][-1], created_category)

    def test_category_service_deletes_existing_category(self):
        self.category_service.delete('men')

        self.assertEqual(
            self.read_data()['categories'], [{'id': 2, 'name': 'women'}]
        )

    def test_category_service_reports_missing_category(self):
        with self.assertRaises(CategoryNotFoundError):
            self.category_service.delete('kids')

    def test_favorite_service_adds_and_removes_favorite(self):
        self.favorite_service.add(2, 3)
        self.favorite_service.remove(1, 1)

        self.assertEqual(
            self.read_data()['favorites'], [{'user_id': 2, 'product_id': 3}]
        )


if __name__ == '__main__':
    unittest.main()
