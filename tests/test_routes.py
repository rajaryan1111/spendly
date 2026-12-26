import unittest

from app import app


class RouteTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_public_pages(self):
        for path in ('/', '/register', '/login'):
            with self.subTest(path=path):
                self.assertEqual(self.client.get(path).status_code, 200)

    def test_placeholder_routes(self):
        for path in ('/logout', '/profile', '/expenses/add',
                     '/expenses/1/edit', '/expenses/1/delete'):
            with self.subTest(path=path):
                response = self.client.get(path)
                self.assertEqual(response.status_code, 200)
                self.assertIn(b'coming in Step', response.data)

    def test_unknown_route(self):
        self.assertEqual(self.client.get('/nonexistent').status_code, 404)


if __name__ == '__main__':
    unittest.main()
