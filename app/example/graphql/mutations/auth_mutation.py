import strawberry
from accounts.models import User
from django.contrib.auth import (
    authenticate,
    login,
    logout,
)
from example.graphql.inputs.auth_input import (
    LoginInput,
    RegisterInput,
)
from example.graphql.types.user_type import UserType


@strawberry.type
class AuthMutation:
    @strawberry.mutation
    def register(
        self,
        input: RegisterInput,
    ) -> UserType:

        user = User.objects.create_user(
            username=input.username,
            email=input.email,
            password=input.password,
        )

        return user

    @strawberry.mutation
    def login(
        self,
        info,
        input: LoginInput,
    ) -> UserType:

        user = authenticate(
            request=info.context.request,
            username=input.username,
            password=input.password,
        )

        if user is None:
            raise ValueError("Invalid username or password.")

        login(
            info.context.request,
            user,
        )

        return user

    @strawberry.mutation
    def logout(
        self,
        info,
    ) -> bool:

        logout(info.context.request)

        return True
