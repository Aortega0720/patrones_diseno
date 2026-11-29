import unittest

from app import app


class AuthenticationTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()
        response = self.client.post(
            '/auth',
            json={'username': 'student', 'password': 'desingp'},
        )
        self.assertEqual(response.status_code, 200)
        self.token = response.get_json()['token']

    def test_login_returns_demo_token(self):
        self.assertEqual(self.token, 'abcd12345')

    def test_products_reject_missing_token(self):
        response = self.client.get('/products')
        self.assertEqual(response.status_code, 401)

    def test_products_reject_invalid_token(self):
        response = self.client.get(
            '/products', headers={'Authorization': 'incorrecto'}
        )
        self.assertEqual(response.status_code, 401)

    def test_products_accept_login_token(self):
        response = self.client.get(
            '/products', headers={'Authorization': self.token}
        )
        self.assertEqual(response.status_code, 200)

    def test_product_creation_rejects_missing_token(self):
        response = self.client.post('/products', json={})
        self.assertEqual(response.status_code, 401)


if __name__ == '__main__':
    unittest.main()
