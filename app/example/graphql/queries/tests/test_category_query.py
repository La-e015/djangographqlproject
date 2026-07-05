from django.test import TestCase
from example.graphql.inputs.category_input import (
    CategoryFilter,
    CategoryOrderBy,
)
from example.graphql.inputs.utiliy_input import FirstLastInput
from example.graphql.queries.category_query import (
    CategoryAllFilterQuery,
    CategoryAllQuery,
    CategoryAnnotateQuery,
)
from inventory.models import Category


class CategoryAllQueryTest(TestCase):
    def setUp(self):
        Category.objects.create(
            name="Phones",
            slug="phones",
            level=1,
            is_active=True,
        )

        Category.objects.create(
            name="Laptops",
            slug="laptops",
            level=2,
            is_active=False,
        )

    def test_all_categories(self):
        result = CategoryAllQuery().all_categories()

        self.assertEqual(len(result), 2)


class CategoryFilterQueryTest(TestCase):
    def setUp(self):
        Category.objects.create(
            name="Phones",
            slug="phones",
            level=1,
            is_active=True,
        )

        Category.objects.create(
            name="Laptop",
            slug="laptop",
            level=2,
            is_active=False,
        )

    def test_filter_active(self):
        where = CategoryFilter(
            is_active=True,
        )

        result = CategoryAllFilterQuery().all_categories_filter(
            where=where,
        )

        self.assertEqual(result.count, 1)
        self.assertEqual(result.records[0].name, "Phones")

    def test_filter_name(self):
        where = CategoryFilter(
            name="Phone",
        )

        result = CategoryAllFilterQuery().all_categories_filter(
            where=where,
        )

        self.assertEqual(result.count, 1)

    def test_order_by_name(self):
        order = CategoryOrderBy(
            field="name",
            direction="asc",
        )

        result = CategoryAllFilterQuery().all_categories_filter(
            order_by=order,
        )

        self.assertEqual(result.records[0].name, "Laptop")

    def test_first_category(self):
        first = FirstLastInput(
            first=True,
        )

        result = CategoryAllFilterQuery().all_categories_filter(
            first_last=first,
        )

        self.assertEqual(result.count, 1)

    def test_last_category(self):
        last = FirstLastInput(
            last=True,
        )

        result = CategoryAllFilterQuery().all_categories_filter(
            first_last=last,
        )

        self.assertEqual(result.count, 1)

    def test_invalid_order(self):
        order = CategoryOrderBy(
            field="price",
            direction="asc",
        )

        with self.assertRaises(ValueError):
            CategoryAllFilterQuery().all_categories_filter(
                order_by=order,
            )

    def test_first_and_last_error(self):
        value = FirstLastInput(
            first=True,
            last=True,
        )

        with self.assertRaises(ValueError):
            CategoryAllFilterQuery().all_categories_filter(
                first_last=value,
            )


class CategoryAnnotateQueryTest(TestCase):
    def setUp(self):
        Category.objects.create(
            name="Phones",
            slug="phones",
            level=1,
            is_active=True,
        )

    def test_annotation_query(self):
        result = CategoryAnnotateQuery().all_categories_annotate()

        self.assertEqual(len(result), 0)
