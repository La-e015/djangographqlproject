import pytest
from accounts.models import User
from django.utils import timezone
from inventory.models import (
    Category,
    Product,
    StockManagement,
)


@pytest.mark.django_db
def test_stock_type():

    user = User.objects.create_user(
        username="john",
        email="john@example.com",
        password="secret",
    )

    category = Category.objects.create(
        name="Phones",
        slug="phones",
        level=1,
        is_active=True,
    )

    product = Product.objects.create(
        owner=user,
        name="iPhone",
        slug="iphone",
        description="Phone",
        is_digital=False,
        is_active=True,
        price=100,
        category=category,
    )

    stock = StockManagement.objects.create(
        product=product,
        quantity=20,
        last_checked_at=timezone.now(),
    )

    assert stock.quantity == 20
    assert stock.product == product
