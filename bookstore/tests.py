from django.test import TestCase
from django.urls import reverse


class OperationalEndpointsTests(TestCase):
    def test_api_overview_lists_public_endpoints(self):
        response = self.client.get(reverse("api-overview"))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["service"], "Bookstore API")
        self.assertIn("health", response.json()["endpoints"])

    def test_health_check_confirms_database_connection(self):
        response = self.client.get(reverse("health-check"))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.json(),
            {"status": "healthy", "database": "connected"},
        )
