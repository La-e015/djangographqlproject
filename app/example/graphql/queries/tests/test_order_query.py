from accounts.models import User
from django.test import TestCase
from inventory.models import Order


class OrderQueryTest(TestCase):
    def setUp(self):
        user = User.objects.create_user(
            username="admin",
            email="admin@test.com",
            password="1234",
        )

        Order.objects.create(
            user=user,
        )

    def test_all_orders(self):
        result = Order.objects.count()

        self.assertEqual(result, 1)
