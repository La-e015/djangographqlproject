from accounts.models import User
from django.test import TestCase
from django.test.client import RequestFactory
from example.graphql.inputs.auth_input import (
    LoginInput,
    RegisterInput,
)
from example.graphql.mutations.auth_mutation import AuthMutation


class Context:
    def __init__(self, request):
        self.request = request


class Info:
    def __init__(self, request):
        self.context = Context(request)


class AuthMutationTest(TestCase):
    def setUp(self):
        self.factory = RequestFactory()

    def test_register(self):

        input = RegisterInput(
            username="john",
            email="john@test.com",
            password="123456",
        )

        user = AuthMutation().register(input)

        self.assertEqual(user.username, "john")
        self.assertEqual(User.objects.count(), 1)

    def test_login(self):

        User.objects.create_user(
            username="john",
            email="john@test.com",
            password="123456",
        )

        request = self.factory.post("/graphql/")
        request.session = self.client.session

        info = Info(request)

        input = LoginInput(
            username="john",
            password="123456",
        )

        user = AuthMutation().login(
            info=info,
            input=input,
        )

        self.assertEqual(user.username, "john")

    def test_invalid_login(self):

        request = self.factory.post("/graphql/")
        request.session = self.client.session

        info = Info(request)

        input = LoginInput(
            username="wrong",
            password="wrong",
        )

        with self.assertRaises(ValueError):
            AuthMutation().login(
                info=info,
                input=input,
            )

    def test_logout(self):

        request = self.factory.post("/graphql/")
        request.session = self.client.session

        info = Info(request)

        result = AuthMutation().logout(info)

        self.assertTrue(result)
