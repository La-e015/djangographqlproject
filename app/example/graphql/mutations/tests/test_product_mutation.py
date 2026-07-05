from decimal import Decimal

from accounts.models import User
from django.test import TestCase
from example.graphql.inputs.order_input import OrderInput
from example.graphql.inputs.order_product_input import OrderProductInput
from example.graphql.mutations.order_mutation import OrderMutation
from inventory.models import (
    Category,
    Product,
)


class Context:
    def __init__(self, user):
        self.user = user


class Info:
    def __init__(self, user):
        self.context = Context(user)


class OrderMutationTest(TestCase):
    def setUp(self):

        self.user = User.objects.create_user(
            username="john",
            email="john@test.com",
            password="123456",
        )

        category = Category.objects.create(
            name="Phones",
            slug="phones",
            level=1,
            is_active=True,
        )

        self.product = Product.objects.create(
            owner=self.user,
            name="Phone",
            slug="phone",
            description="Phone",
            is_digital=False,
            is_active=True,
            price=Decimal("100"),
            category=category,
        )

    def test_create_order(self):

        info = Info(self.user)

        input = OrderInput(
            user_id=self.user.id,
            products=[
                OrderProductInput(
                    product_id=self.product.id,
                    quantity=2,
                )
            ],
        )

        order = OrderMutation().create_order(
            info=info,
            input=input,
        )

        self.assertEqual(order.user, self.user)
