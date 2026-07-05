from decimal import Decimal

from example.graphql.inputs.product_input import (
    ProductInput,
    ProductPartialUpdateInput,
    ProductUpdateInput,
    ProductWithStockInput,
)


def test_product_input():

    product = ProductInput(
        name="Laptop",
        slug="laptop",
        description="Gaming laptop",
        is_digital=False,
        is_active=True,
        price=Decimal("25000.00"),
        category_id=1,
    )

    assert product.name == "Laptop"
    assert product.category_id == 1


def test_product_update():

    product = ProductUpdateInput(
        id=1,
        name="Laptop",
        slug="laptop",
        description="Gaming",
        is_digital=False,
        is_active=True,
        price=Decimal("15000"),
        category_id=3,
    )

    assert product.id == 1
    assert product.category_id == 3


def test_product_partial():

    product = ProductPartialUpdateInput(
        id=5,
        name="Phone",
    )

    assert product.id == 5
    assert product.name == "Phone"
    assert product.slug is None


def test_product_stock():

    product = ProductWithStockInput(
        name="TV",
        slug="tv",
        description="Smart TV",
        is_digital=False,
        is_active=True,
        price=Decimal("10000"),
        category_id=2,
        quantity=50,
    )

    assert product.quantity == 50
