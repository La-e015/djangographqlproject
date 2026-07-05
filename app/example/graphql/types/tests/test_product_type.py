import pytest
from accounts.models import User
from django.utils import timezone
from example.graphql.types.product_type import (
    ProductSummaryType,
    ProductWithStockType,
)
from inventory.models import (
    Category,
    Product,
    StockManagement,
)


@pytest.mark.django_db
def test_product_type():

    user = User.objects.create_user(
        username="john",
        email="john@example.com",
        password="secret",
    )

    category = Category.objects.create(
        name="Electronics",
        slug="electronics",
        is_active=True,
        level=1,
    )

    product = Product.objects.create(
        owner=user,
        name="Laptop",
        slug="laptop",
        description="Gaming",
        is_digital=False,
        is_active=True,
        price=25000,
        category=category,
    )

    stock = StockManagement.objects.create(
        product=product,
        quantity=15,
        last_checked_at=timezone.now(),
    )

    assert product.owner == user
    assert product.category == category
    assert product.stockmanagement == stock


def test_product_summary_type():

    summary = ProductSummaryType(
        products=[],
        total_price=100,
        average_price=50,
        min_price=10,
        max_price=90,
    )

    assert summary.total_price == 100
    assert summary.average_price == 50
    assert summary.min_price == 10
    assert summary.max_price == 90


def test_product_with_stock_type():

    wrapper = ProductWithStockType(
        product=None,
        stock=None,
        category=None,
    )

    assert wrapper.product is None
    assert wrapper.stock is None
    assert wrapper.category is None
