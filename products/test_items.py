from django.contrib.auth.models import User
from rest_framework.test import APITestCase


class Items(APITestCase):
    def test_public_reads_authenticated_writes(self):
        url = "/api/products/items/"
        self.assertIn(self.client.post(url, {}).status_code, (401, 403))
        self.client.force_authenticate(User.objects.create_user("chef"))
        self.assertEqual(self.client.post(url, {"item_name":"Tea", "item_price":"-1"}).status_code, 400)
        self.assertEqual(self.client.post(url, {"item_name":" Tea ", "item_price":"12.50"}).status_code, 201)
        self.client.force_authenticate(user=None)
        self.assertEqual(self.client.get(url, {"q":"tea"}).data[0]["item_name"], "Tea")
        self.assertFalse(self.client.get(url, {"q":"coffee"}).data)
