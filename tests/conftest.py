import pytest
from rest_framework.test import APIClient
from model_bakery import baker


@pytest.fixture
def user():
    """Создаёт обычного пользователя."""
    return baker.make('auth.User', username='testuser')


@pytest.fixture
def auth_client(user):
    """Аутентифицированный API клиент."""
    client = APIClient()
    client.force_authenticate(user=user)
    return client


@pytest.fixture
def lesson():
    # Отдельный юзер для того, чтобы проверить, что пользователь имеет доступ к урокам не своего авторства.
    user_author = baker.make('auth.User', username='test_user_author')
    return baker.make('lessons.Lesson', author=user_author, title='Test Lesson')
