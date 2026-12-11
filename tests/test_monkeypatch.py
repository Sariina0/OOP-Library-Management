import os
import sys
from pathlib import Path



def get_username():
    return os.getenv("USERNAME", "Guest")


def get_book_price():
    return 500


class Book:
    category = "Programming"


discounts = {
    "student": 10,
    "teacher": 15
}



def test_monkeypatch_setenv(monkeypatch):
    monkeypatch.setenv("USERNAME", "Sarina")

    assert get_username() == "Sarina"



def test_monkeypatch_delenv(monkeypatch):
    monkeypatch.delenv("USERNAME", raising=False)

    assert get_username() == "Guest"



def test_monkeypatch_setattr(monkeypatch):
    monkeypatch.setattr(
        sys.modules[__name__],
        "get_book_price",
        lambda: 100
    )

    assert get_book_price() == 100



def test_monkeypatch_setitem(monkeypatch):
    monkeypatch.setitem(discounts, "student", 30)

    assert discounts["student"] == 30
    assert discounts["teacher"] == 15



def test_monkeypatch_delattr(monkeypatch):
    assert hasattr(Book, "category")

    monkeypatch.delattr(Book, "category")

    assert not hasattr(Book, "category")



def test_monkeypatch_delitem(monkeypatch):
    assert "student" in discounts

    monkeypatch.delitem(discounts, "student")

    assert "student" not in discounts
    assert "teacher" in discounts



def test_monkeypatch_chdir(monkeypatch, tmp_path):
    original_path = Path.cwd()

    monkeypatch.chdir(tmp_path)

    assert Path.cwd() == tmp_path



def test_monkeypatch_syspath_prepend(monkeypatch, tmp_path):
    new_path = str(tmp_path)

    monkeypatch.syspath_prepend(new_path)

    assert sys.path[0] == new_path