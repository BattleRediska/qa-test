from rest_framework.test import APIClient
import pytest


@pytest.mark.django_db
class TestLessonViewSet:

    def test_client_get_all(self, auth_client, lesson):
        response = auth_client.get('/api/lessons/')
        assert response.status_code == 200
        assert len(response.data) == 1
        assert response.data[0]['id'] == lesson.id

    def test_client_get_by_id(self, auth_client, lesson):
        response = auth_client.get('/api/lessons/1/')
        assert response.status_code == 200
        assert response.data['id'] == lesson.id

    def test_client_post(self, auth_client, lesson, user):
        response = auth_client.post('/api/lessons/', {'title': 'Test Lesson 2', 'author': user.id})
        assert response.status_code == 201
        assert response.data['title'] == 'Test Lesson 2'
        response = auth_client.get(f'/api/lessons/{response.data["id"]}/')
        assert response.status_code == 200

    def test_client_unauth(self, lesson):
        client = APIClient()
        response = client.get('/api/lessons/')
        assert response.status_code == 401
        assert response.data['detail'] == 'Authentication credentials were not provided.'