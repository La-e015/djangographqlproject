from decimal import Decimal

from django.test import TestCase
from example.graphql.inputs.utiliy_input import PageInput
from example.graphql.queries.product_query import (
    ProductAllQuery,
    ProductQuery,
)
from inventory.models import (
    Category,
    Product,
)


class ProductSummaryQueryTest(TestCase):
    def setUp(self):
        category = Category.objects.create(
            name="Phones",
            slug="phones",
            level=1,
            is_active=True,
        )

        Product.objects.create(
            name="iPhone",
            slug="iphone",
            description="Apple",
            is_active=True,
            is_digital=False,
            price=Decimal("100"),
            category=category,
        )

        Product.objects.create(
            name="Samsung",
            slug="samsung",
            description="Android",
            is_active=True,
            is_digital=False,
            price=Decimal("200"),
            category=category,
        )

    def test_all_products(self):
        result = ProductAllQuery().all_products()

        self.assertEqual(len(result.products), 2)

    def test_price_filter(self):
        result = ProductAllQuery().all_products(
            price_gte=150,
        )

        self.assertEqual(len(result.products), 1)

    def test_name_filter(self):
        result = ProductAllQuery().all_products(
            name_contains="iphone",
        )

        self.assertEqual(len(result.products), 1)

    def test_active_filter(self):
        result = ProductAllQuery().all_products(
            is_active=True,
        )

        self.assertEqual(len(result.products), 2)

    def test_summary(self):
        result = ProductAllQuery().all_products()

        self.assertEqual(result.total_price, Decimal("300"))
        self.assertEqual(result.min_price, Decimal("100"))
        self.assertEqual(result.max_price, Decimal("200"))


class ProductPaginationQueryTest(TestCase):
    def setUp(self):
        category = Category.objects.create(
            name="Phones",
            slug="phones",
            level=1,
            is_active=True,
        )

        for i in range(15):
            Product.objects.create(
                name=f"Phone{i}",
                slug=f"phone-{i}",
                description="Phone",
                is_active=True,
                is_digital=False,
                price=Decimal("10"),
                category=category,
            )

    def test_page_one(self):
        page = PageInput(
            page=1,
        )

        result = ProductQuery().all_products_pagination(
            pagination=page,
        )

        self.assertEqual(result.count, 15)
        self.assertEqual(len(result.records), 10)

    def test_page_two(self):
        page = PageInput(
            page=2,
        )

        result = ProductQuery().all_products_pagination(
            pagination=page,
        )

        self.assertEqual(len(result.records), 5)
