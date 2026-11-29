import json
import os
import tempfile
import unittest
from unittest.mock import patch

from app import app
from utils.database_connection import DatabaseConnection


class FavoritesTests(unittest.TestCase):
    def test_save_favorites_preserves_other_json_collections(self):
        original_data = {
            'products': [{'id': 1, 'name': 'T-Shirt'}],
            'categories': [{'id': 1, 'name': 'men'}],
            'favorites': [
                {'user_id': 1, 'product_id': 1},
                {'user_id': 2, 'product_id': 2},
            ],
        }
        updated_favorites = [{'user_id': 2, 'product_id': 2}]

        with tempfile.TemporaryDirectory() as directory:
            data_path = os.path.join(directory, 'db.json')
            with open(data_path, 'w') as json_file:
                json.dump(original_data, json_file)

            database = DatabaseConnection(data_path)
            database.connect()
            database.save_favorites(updated_favorites)

            with open(data_path, 'r') as json_file:
                saved_data = json.load(json_file)

        self.assertEqual(saved_data['favorites'], updated_favorites)
        self.assertEqual(saved_data['products'], original_data['products'])
        self.assertEqual(saved_data['categories'], original_data['categories'])

    def test_delete_favorite_persists_remaining_records(self):
        existing_favorites = [
            {'user_id': 1, 'product_id': 10},
            {'user_id': 2, 'product_id': 20},
        ]
        expected_favorites = [existing_favorites[1]]

        with patch('endpoints.favorites.DatabaseConnection') as database_factory:
            database = database_factory.return_value
            database.get_favorites.return_value = existing_favorites
            client = app.test_client()
            response = client.delete(
                '/favorites',
                json={'user_id': 1, 'product_id': 10},
                headers={'Authorization': 'abcd12345'},
            )

        self.assertEqual(response.status_code, 200)
        database.save_favorites.assert_called_once_with(expected_favorites)

    def test_delete_favorite_requires_authentication(self):
        response = app.test_client().delete(
            '/favorites', json={'user_id': 1, 'product_id': 10}
        )
        self.assertEqual(response.status_code, 401)


if __name__ == '__main__':
    unittest.main()
