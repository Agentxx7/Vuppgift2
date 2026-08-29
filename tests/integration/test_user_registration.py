import pytest

from src.user_repository import UserRepository
from src.user_service import UserService


@pytest.mark.integration
def test_register_saves_user_and_calls_repository_once(mocker):
    repository = UserRepository()
    service = UserService(repository)
    spy = mocker.spy(repository, "save")
    username = "anna"

    service.register(username)

    assert repository.exists(username)
    spy.assert_called_once_with(username)
