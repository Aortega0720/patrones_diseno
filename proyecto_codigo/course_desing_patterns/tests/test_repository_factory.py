import json
import os
import tempfile
import unittest
from pathlib import Path

from utils.repository_factory import RepositoryFactory


class RepositoryFactoryTests(unittest.TestCase):
    def test_default_data_path_is_absolute_and_inside_project(self):
        expected_path = Path(__file__).resolve().parents[1] / 'db.json'

        factory = RepositoryFactory()

        self.assertEqual(factory.data_file_path, expected_path.resolve())

    def test_factory_repositories_use_configured_data_file(self):
        data = {
            'products': [{'id': 1, 'name': 'T-Shirt'}],
            'categories': [{'id': 1, 'name': 'men'}],
            'favorites': [{'user_id': 1, 'product_id': 1}],
        }
        with tempfile.TemporaryDirectory() as directory:
            data_file_path = os.path.join(directory, 'db.json')
            with open(data_file_path, 'w') as json_file:
                json.dump(data, json_file)

            factory = RepositoryFactory(data_file_path)

            self.assertEqual(factory.create_product_repository().get_all(), data['products'])
            self.assertEqual(factory.create_category_repository().get_all(), data['categories'])
            self.assertEqual(factory.create_favorite_repository().get_all(), data['favorites'])


if __name__ == '__main__':
    unittest.main()
