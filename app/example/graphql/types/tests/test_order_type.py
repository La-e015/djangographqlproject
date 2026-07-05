import pytest
from accounts.models import User
from inventory.models import (
    Category,
    Order,
    OrderProduct,
    Product,
)


@pytest.mark.django_db
def test_order_type():

    user = User.objects.create_user(
        username="john",
        email="john@example.com",
        password="secret",
    )

    category = Category.objects.create(
        name="Electronics",
        slug="electronics",
        level=1,
        is_active=True,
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

    order = Order.objects.create(
        user=user,
    )

    item = OrderProduct.objects.create(
        order=order,
        product=product,
        quantity=3,
    )

    assert order.user == user
    assert item.product == product
    assert item.quantity == 3
