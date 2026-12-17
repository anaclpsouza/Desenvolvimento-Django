from django.test import TestCase


class EventosBaseTests(TestCase):
    def test_home_route_is_available(self):
        response = self.client.get('/')

        self.assertEqual(response.status_code, 200)
