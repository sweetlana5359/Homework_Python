import pytest
from yougile_page import YougilePage


BASE_URL = 'https://ru.yougile.com/api-v2'
TOKEN = ''


@pytest.fixture
def api():
    return YougilePage(BASE_URL, TOKEN)


def test_create_project_positive(api):
    response = api.create_project(
        {'title': 'Тест'}
    )
    assert response.status_code == 201
    assert 'id' in response.json()


def test_create_project_negative(api):
    response = api.create_project(
        {'title': ''}
    )
    assert response.status_code == 400


def test_update_project_positive(api):
    response = api.create_project(
        {'title': 'Тест'}
    )
    project_id = response.json()['id']
    update_response = api.update_project(
        project_id, {'title': 'Новейший проект'}
    )
    assert update_response.status_code == 200
    assert 'id' in update_response.json()
    get_response = api.get_project(project_id)
    assert get_response.json()['title'] == 'Новейший проект'


def test_update_project_negative(api):
    update_response = api.update_project(
        '123-456-789', {'title': 'Новый проект'}
    )
    assert update_response.status_code == 404


def test_get_project_positive(api):
    response = api.create_project(
        {'title': 'Тест'}
    )
    project_id = response.json()['id']
    get_response = api.get_project(project_id)
    assert get_response.status_code == 200
    assert 'id' in get_response.json()


def test_get_project_negative(api):
    get_response = api.get_project('123-456-789')
    assert get_response.status_code == 404
