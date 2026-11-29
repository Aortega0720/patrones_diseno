import unittest

from app import app


class CategoryTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()
        login = self.client.post(
            '/auth',
            json={'username': 'student', 'password': 'desingp'},
        )
        self.assertEqual(login.status_code, 200)
        self.headers = {'Authorization': login.get_json()['token']}

    def test_create_existing_category_returns_bad_request(self):
        response = self.client.post(
            '/categories',
            json={'name': 'men'},
            headers=self.headers,
        )
        self.assertEqual(response.status_code, 400)

    def test_delete_missing_category_returns_not_found(self):
        response = self.client.delete(
            '/categories',
            json={'name': '__no_existe__'},
            headers=self.headers,
        )
        self.assertEqual(response.status_code, 404)


if __name__ == '__main__':
    unittest.main()
