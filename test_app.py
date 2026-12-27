import unittest
from app import app, sample
from werkzeug.datastructures import MultiDict


class WineTest(unittest.TestCase):
    def test_predictions(self):
        client = app.test_client()
        self.assertEqual(client.get("/health").status_code, 200)
        self.assertEqual(client.get("/").data.count(b'type="number"'), 11)
        self.assertIn(b'6.51 / 10', client.post("/", data=sample).data)
        duplicate = MultiDict(sample)
        duplicate.add("pH", "3")
        for data in [{}, duplicate, *[dict(sample, pH=v) for v in ("nan","inf","-1","bad")]]:
            self.assertEqual(client.post("/", data=data).status_code, 400)
