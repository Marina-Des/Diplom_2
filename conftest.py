import pytest
import allure
import time
from data import UserData
from reqs import UserRequests
from helpers import Helpers



@pytest.fixture
def user_creation_before_test_and_deletion_after_test():
    user_data=UserData.user_data_random_creation(True, True, True)
    response_create = UserRequests.user_creation(user_data)

    yield user_data

    response_login = UserRequests.user_login(user_data)
    bearer = response_login.json().get('accessToken')
    response_del = UserRequests.user_deletion(user_data, bearer)



@pytest.fixture
def user_deletion_after_test ():
    with allure.step('Фикстура после теста удаляет созданный в ходе теста аккаунт пользователя'):
        pass
    created_user_data ={}
    def _user_deletion_after_test (data):
        created_user_data = data

    yield _user_deletion_after_test

    resp_login = UserRequests.user_login (created_user_data)

    resp_login.json().get('accessToken') and \
    UserRequests.user_deletion(created_user_data, resp_login.json().get('accessToken'))




@pytest.fixture
def order_deletion_after_test():
    pass