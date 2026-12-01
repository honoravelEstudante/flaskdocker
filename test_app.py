import unittest
import socket
from app import app


class TestBookAPI(unittest.TestCase):

    def setUp(self):
        self.client = app.test_client()

    def test_home(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)

        data = response.get_json()

        self.assertEqual(data["application"], "University Book API")
        self.assertEqual(data["version"], "1.0")
        self.assertEqual(data["hostname"], socket.gethostname())

    def test_list_books(self):
        response = self.client.get("/books")
        self.assertEqual(response.status_code, 200)

        data = response.get_json()

        self.assertIsInstance(data, list)
        self.assertEqual(len(data), 3)

    def test_get_book(self):
        response = self.client.get("/books/1")
        self.assertEqual(response.status_code, 200)

        data = response.get_json()

        self.assertEqual(data["id"], 1)
        self.assertEqual(data["title"], "Learning Python")

    def test_get_book_not_found(self):
        response = self.client.get("/books/999")
        self.assertEqual(response.status_code, 404)

        data = response.get_json()

        self.assertEqual(data["error"], "Book not found")

    def test_invalid_book_id(self):
        response = self.client.get("/books/abc")
        self.assertEqual(response.status_code, 404)

    def test_health(self):
        response = self.client.get("/health")
        self.assertEqual(response.status_code, 200)

        data = response.get_json()

        self.assertEqual(data["status"], "healthy")

    def test_invalid_http_method(self):
        response = self.client.post("/books")
        self.assertEqual(response.status_code, 405)


if __name__ == "__main__":
    unittest.main()