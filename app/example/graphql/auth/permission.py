import strawberry
from inventory.models import Order, Product


class IsAuthenticated(strawberry.permission.BasePermission):
    message = "you must be logged in"

    def has_permission(self, source, info, **kwargs):
        return info.context.user.is_authenticated

    def is_product_owner(product_id: int, User):
        try:
            product = Product.objects.get(id=product_id)
        except product.DoestNotExit:
            raise ValueError("product does not exist.")
        if product.owner != User:
            raise ValueError("you do not own this product.")

        return product


class IsAdmin(strawberry.permission.BasePermission):
    message = "Administrator privileges required."

    def has_permission(self, source, info, **kwargs):
        user = info.context.request.user

        return user.is_authenticated and user.is_staff or user.is_superuser

    def get_owned_product(product_id, User):
        product = Product.objects.get(id=product_id)

        if User.is_staff or User.is_superuser:
            return product

    def get_owned_order(oder_id, user):
        order = Order.objects.get(id=oder_id)

        if user.is_staff or user.is_superuser:
            return order
