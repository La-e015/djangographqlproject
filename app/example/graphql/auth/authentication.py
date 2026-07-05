from strawberry.types import Info


def current_user(info: Info):
    User = info.context.request

    return User if User.is_authenticated else None
