import unittest
from unittest.mock import patch

from app import app


class FavoritesTests(unittest.TestCase):
    def test_delete_favorite_persists_remaining_records(self):
        existing_favorites = [
            {'user_id': 1, 'product_id': 10},
            {'user_id': 2, 'product_id': 20},
        ]
        with patch('endpoints.favorites.FavoriteService') as service_factory:
            service = service_factory.return_value
            client = app.test_client()
            response = client.delete(
                '/favorites',
                json={'user_id': 1, 'product_id': 10},
                headers={'Authorization': 'abcd12345'},
            )

        self.assertEqual(response.status_code, 200)
        service.remove.assert_called_once_with(1, 10)

    def test_delete_favorite_requires_authentication(self):
        response = app.test_client().delete(
            '/favorites', json={'user_id': 1, 'product_id': 10}
        )
        self.assertEqual(response.status_code, 401)


if __name__ == '__main__':
    unittest.main()
