import pytest
from models import Library, Book


@pytest.fixture
def library():
    return Library()


@pytest.fixture
def book():
    return Book("Python", "John", 100)