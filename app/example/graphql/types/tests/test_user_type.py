import pytest
from accounts.models import User


@pytest.mark.django_db
def test_user_type():

    user = User.objects.create_user(
        username="john",
        email="john@example.com",
        password="secret123",
    )

    assert user.username == "john"
    assert user.email == "john@example.com"
