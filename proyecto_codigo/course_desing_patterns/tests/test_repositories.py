import json
import os
import tempfile
import unittest

from utils.repositories import (
    CategoryRepository,
    FavoriteRepository,
    ProductRepository,
)


class RepositoryTests(unittest.TestCase):
    def setUp(self):
        self.temporary_directory = tempfile.TemporaryDirectory()
        self.file_path = os.path.join(self.temporary_directory.name, 'db.json')
        self.original_data = {
            'products': [{'id': 1, 'name': 'T-Shirt'}],
            'categories': [{'id': 1, 'name': 'men'}, {'id': 2, 'name': 'women'}],
            'favorites': [{'user_id': 1, 'product_id': 1}],
        }
        with open(self.file_path, 'w') as json_file:
            json.dump(self.original_data, json_file)

    def tearDown(self):
        self.temporary_directory.cleanup()

    def read_data(self):
        with open(self.file_path, 'r') as json_file:
            return json.load(json_file)

    def test_product_repository_add_preserves_other_collections(self):
        new_product = {'id': 2, 'name': 'Dress'}

        ProductRepository(self.file_path).add(new_product)

        saved_data = self.read_data()
        self.assertEqual(saved_data['products'][-1], new_product)
        self.assertEqual(saved_data['categories'], self.original_data['categories'])
        self.assertEqual(saved_data['favorites'], self.original_data['favorites'])

    def test_category_repository_removes_by_name(self):
        repository = CategoryRepository(self.file_path)

        removed = repository.remove_by_name('men')

        saved_data = self.read_data()
        self.assertTrue(removed)
        self.assertEqual(saved_data['categories'], [{'id': 2, 'name': 'women'}])
        self.assertEqual(saved_data['products'], self.original_data['products'])

    def test_favorite_repository_add_and_replace_collection(self):
        repository = FavoriteRepository(self.file_path)
        new_favorite = {'user_id': 2, 'product_id': 2}
        repository.add(new_favorite)
        repository.save_all([new_favorite])

        saved_data = self.read_data()
        self.assertEqual(saved_data['favorites'], [new_favorite])
        self.assertEqual(saved_data['products'], self.original_data['products'])
        self.assertEqual(saved_data['categories'], self.original_data['categories'])


if __name__ == '__main__':
    unittest.main()
