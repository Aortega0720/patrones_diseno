import unittest
from unittest.mock import patch

from app import app


class FavoritesTests(unittest.TestCase):
    def test_delete_favorite_persists_remaining_records(self):
        existing_favorites = [
            {'user_id': 1, 'product_id': 10},
            {'user_id': 2, 'product_id': 20},
        ]
        expected_favorites = [existing_favorites[1]]

        with patch('endpoints.favorites.RepositoryFactory') as repository_factory:
            repository = repository_factory.return_value.create_favorite_repository.return_value
            repository.get_all.return_value = existing_favorites
            client = app.test_client()
            response = client.delete(
                '/favorites',
                json={'user_id': 1, 'product_id': 10},
                headers={'Authorization': 'abcd12345'},
            )

        self.assertEqual(response.status_code, 200)
        repository.save_all.assert_called_once_with(expected_favorites)

    def test_delete_favorite_requires_authentication(self):
        response = app.test_client().delete(
            '/favorites', json={'user_id': 1, 'product_id': 10}
        )
        self.assertEqual(response.status_code, 401)


if __name__ == '__main__':
    unittest.main()
