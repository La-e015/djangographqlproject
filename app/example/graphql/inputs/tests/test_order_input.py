from example.graphql.inputs.order_input import (
    OrderInput,
    OrderUpdateProductsInput,
)
from example.graphql.inputs.order_product_input import (
    OrderProductInput,
    OrderProductUpdateInput,
)


def test_order_input():

    product = OrderProductInput(
        product_id=1,
        quantity=2,
    )

    order = OrderInput(
        user_id=5,
        products=[product],
    )

    assert order.user_id == 5
    assert len(order.products) == 1
    assert order.products[0].product_id == 1


def test_update_order_input():

    product = OrderProductUpdateInput(
        product_id=10,
        quantity=7,
    )

    order = OrderUpdateProductsInput(
        order_id=8,
        products=[product],
    )

    assert order.order_id == 8
    assert order.products[0].quantity == 7
