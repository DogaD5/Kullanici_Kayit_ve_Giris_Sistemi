import pytest
import sqlite3
from registration.registration import create_db, add_user, authenticate_user, display_users


@pytest.fixture
def setup_database(tmp_path, monkeypatch):
    """Geçici test veri tabanı oluşturur."""
    monkeypatch.chdir(tmp_path)
    create_db()


@pytest.fixture
def connection(setup_database):
    conn = sqlite3.connect('users.db')
    yield conn
    conn.close()


# 1. Veri tabanı oluşturma testi
def test_create_db(connection):
    cursor = connection.cursor()

    cursor.execute("PRAGMA table_info(users)")
    columns = cursor.fetchall()

    column_names = [column[1] for column in columns]

    assert len(columns) == 3
    assert "username" in column_names
    assert "email" in column_names
    assert "password" in column_names


# 2. Yeni kullanıcı ekleme testi
def test_add_new_user(connection):
    result = add_user("Ahmet", "ahmet@example.com", "123456")

    assert result is True

    cursor = connection.cursor()
    cursor.execute(
        "SELECT username, email FROM users WHERE username=?",
        ("Ahmet",)
    )

    user = cursor.fetchone()

    assert user is not None
    assert user[0] == "Ahmet"
    assert user[1] == "ahmet@example.com"