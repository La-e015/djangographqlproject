import strawberry_django
from accounts.models import User
from strawberry import auto


@strawberry_django.type(User)
class UserType:
    id: auto
    username: auto
    email: auto
