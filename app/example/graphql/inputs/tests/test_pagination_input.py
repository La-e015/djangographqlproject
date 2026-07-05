from example.graphql.inputs.pagination_input import (
    FirstLastInput,
    PageInput,
)


def test_first_last():

    page = FirstLastInput(
        first=True,
        last=False,
    )

    assert page.first is True
    assert page.last is False


def test_page_input():

    page = PageInput(
        page=7,
    )

    assert page.page == 7
