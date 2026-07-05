from example.graphql.inputs.order_product_input import (
    OrderProductInput,
    OrderProductUpdateInput,
)


def test_order_product():

    item = OrderProductInput(
        product_id=2,
        quantity=9,
    )

    assert item.product_id == 2
    assert item.quantity == 9


def test_order_product_update():

    item = OrderProductUpdateInput(
        product_id=5,
        quantity=15,
    )

    assert item.product_id == 5
    assert item.quantity == 15
