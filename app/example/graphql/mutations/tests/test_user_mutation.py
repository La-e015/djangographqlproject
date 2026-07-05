from accounts.models import User
from django.test import TestCase
from example.graphql.inputs.user_input import UserInput
from example.graphql.mutations.user_mutation import UserMutation


class UserMutationTest(TestCase):
    def test_create_user(self):

        input = UserInput(
            username="john",
            email="john@test.com",
            password="123456",
        )

        user = UserMutation().create_user(input)

        self.assertEqual(user.username, "john")
        self.assertEqual(User.objects.count(), 1)
