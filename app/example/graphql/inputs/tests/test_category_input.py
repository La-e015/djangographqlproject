from example.graphql.inputs.category_input import (
    CategoryFilter,
    CategoryInput,
    CategoryOrderBy,
    DeleteCategoryInput,
)


def test_category_filter():

    filter = CategoryFilter(
        is_active=True,
        name="Electronics",
    )

    assert filter.is_active is True
    assert filter.name == "Electronics"


def test_category_order():

    order = CategoryOrderBy(
        field="name",
        direction="asc",
    )

    assert order.field == "name"
    assert order.direction == "asc"


def test_delete_category():

    delete = DeleteCategoryInput(
        id=5,
    )

    assert delete.id == 5


def test_category_input():

    category = CategoryInput(
        name="Phones",
        slug="phones",
        is_active=True,
        level=1,
        parent_id=None,
    )

    assert category.name == "Phones"
    assert category.slug == "phones"
    assert category.is_active is True
    assert category.level == 1
    assert category.parent_id is None
