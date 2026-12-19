import pytest
import sqlite3
from registration.registration import create_db, add_user, authenticate_user, display_users


@pytest.fixture
def setup_database(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    create_db()


@pytest.fixture
def connection(setup_database):
    conn = sqlite3.connect('users.db')
    yield conn
    conn.close()


# 1. Veri tabanı oluşturma testi
def test_create_db(setup_database, connection):
    cursor = connection.cursor()
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='users';")
    table_exists = cursor.fetchone()
    assert table_exists, "Users tablosu bulunamadı."


# 2. Yeni kullanıcı ekleme testi
def test_add_new_user(setup_database, connection):
    add_user('testuser', 'testuser@example.com', 'password123')

    cursor = connection.cursor()
    cursor.execute("SELECT * FROM users WHERE username='testuser';")
    user = cursor.fetchone()

    assert user, "Kullanıcı veri tabanına eklenemedi."


# 6. Yanlış şifre testi
def test_wrong_password(setup_database):
    assert add_user("Ahmet", "ahmet@example.com", "123456")

    result = authenticate_user("Ahmet", "yanlissifre")

    assert result is False


# 7. Kullanıcı listeleme testi
def test_display_users(setup_database, capsys):
    assert add_user("Ahmet", "ahmet@example.com", "123456")
    assert add_user("Ayse", "ayse@example.com", "654321")

    display_users()

    captured = capsys.readouterr()

    assert "Ahmet" in captured.out
    assert "ahmet@example.com" in captured.out
    assert "Ayse" in captured.out
    assert "ayse@example.com" in captured.out
    assert "123456" not in captured.out
    assert "654321" not in captured.out