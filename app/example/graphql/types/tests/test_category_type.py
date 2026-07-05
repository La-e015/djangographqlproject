import pytest
from example.graphql.types.category_type import (
    CategoryAnnotateType,
    DeleteStatus,
)
from inventory.models import Category


@pytest.mark.django_db
def test_category_type():

    category = Category.objects.create(
        name="Electronics",
        slug="electronics",
        is_active=True,
        level=1,
    )

    assert category.name == "Electronics"
    assert category.slug == "electronics"
    assert category.is_active is True
    assert category.level == 1


def test_delete_status():

    status = DeleteStatus(
        success=True,
        message="Deleted successfully",
    )

    assert status.success is True
    assert status.message == "Deleted successfully"


def test_category_annotation():

    annotation = CategoryAnnotateType(
        name="Phones",
        product_count=12,
    )

    assert annotation.name == "Phones"
    assert annotation.product_count == 12
