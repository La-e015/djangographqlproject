from example.graphql.inputs.auth_input import (
    LoginInput,
    RegisterInput,
)


def test_register_input():

    input = RegisterInput(
        username="john",
        email="john@example.com",
        password="secret123",
    )

    assert input.username == "john"
    assert input.email == "john@example.com"
    assert input.password == "secret123"


def test_login_input():

    input = LoginInput(
        username="john",
        password="secret123",
    )

    assert input.username == "john"
    assert input.password == "secret123"
