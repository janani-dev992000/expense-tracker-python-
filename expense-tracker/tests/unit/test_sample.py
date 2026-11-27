#basic test case
def calculate_total(amounts):
    return sum(amounts)


def test_calculate_total():
    result = calculate_total([100, 200, 300])

    assert result == 600


#without fixture
def test_user_name():
    user = {"name": "Ajay", "age": 25}
    assert user["name"] == "Ajay"


def test_user_age():
    user = {"name": "Ajay", "age": 25}
    assert user["age"] == 25


import pytest


#with fixture
@pytest.fixture
def user():
    return {
        "name": "Ajay",
        "age": 25
    }


def test_user_name(user):
    assert user["name"] == "Ajay"


def test_user_age(user):
    assert user["age"] == 25