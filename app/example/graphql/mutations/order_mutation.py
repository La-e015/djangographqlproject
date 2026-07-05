import strawberry
from django.db import transaction
from example.graphql.auth.permission import IsAuthenticated
from example.graphql.inputs.order_input import (
    OrderInput,
    OrderUpdateProductsInput,
)
from example.graphql.types.order_type import OrderType
from inventory.models import (
    Order,
    OrderProduct,
    Product,
)


@strawberry.type
class OrderUpdateMutation:
    @strawberry.mutation(permission_classes=[IsAuthenticated])
    def update_order_products(
        self,
        info,
        input: OrderUpdateProductsInput,
    ) -> OrderType:

        try:
            order = Order.objects.get(id=input.order_id)

        except Order.DoesNotExist:
            raise ValueError(f"Order with ID {input.order_id} was not found.")

        # if order.user != info.context.user and not info.context.user.is_superuser:
        #     raise ValueError("You cannot update another user's order.")

        with transaction.atomic():
            OrderProduct.objects.filter(order=order).delete()

            for item in input.products:
                try:
                    product = Product.objects.get(id=item.product_id)

                except Product.DoesNotExist:
                    raise ValueError(
                        f"Product with ID {item.product_id} was not found."
                    )

                OrderProduct.objects.create(
                    order=order,
                    product=product,
                    quantity=item.quantity,
                )

        return order


@strawberry.type
class OrderMutation:
    @strawberry.mutation(permission_classes=[IsAuthenticated])
    def create_order(
        self,
        info,
        input: OrderInput,
    ) -> OrderType:

        with transaction.atomic():
            order = Order.objects.create(
                user=info.context.user,
            )

            for item in input.products:
                product = Product.objects.get(id=item.product_id)

                OrderProduct.objects.create(
                    # order=order,
                    product=product,
                    quantity=item.quantity,
                )

        return order
