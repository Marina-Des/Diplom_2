import pytest
import allure

from reqs import UserRequests as UsReqs
from helpers import GenerateData



class TestUser:


    # Создание пользователя:
    #    создать уникального пользователя;
    #    создать пользователя и не заполнить одно из обязательных полей.

    @allure.title('Создание пользователя')
    @allure.description('Создаем пользователя с заполнением всех полей - эл.почта, пароль, имя - и с оставленим пустым одного из них')
    @pytest.mark.parametrize('is_email,is_passwors,is_name,target_status_code,target_key,target_message', [
        [True,True,True,200,'success', True],
        [True,True,False,403,'message','Email, password and name are required fields'],
        [True,False,True,403,'message','Email, password and name are required fields'],
        [False,True,True,403,'message','Email, password and name are required fields']
    ])
    def test_user_creation_fields_presence(self, is_email, is_passwors, is_name, target_status_code, target_key, target_message, user_deletion_after_test):
        user_data = GenerateData.user_data_random_creation(is_email,is_passwors,is_name)
        response = UsReqs.user_creation(user_data)

        user_deletion_after_test(user_data)
        
        assert \
            (response.status_code == target_status_code) and \
            (response.json().get(target_key) == target_message)



    # Создание пользователя:
    #     создать пользователя, который уже зарегистрирован;

    @allure.title('Создание уже зарегистрированного пользователя')
    @allure.description('Создаем пользователя, потом снова создаем пользователя с теми же данными')
    def test_user_creation_existing_user(self, user_creation_before_test_and_deletion_after_test):
        user_data = user_creation_before_test_and_deletion_after_test
        response = UsReqs.user_creation(user_data)
        assert (response.status_code == 403) and ( ('message', 'User already exists') in response.json().items())




    # Логин пользователя:
    #     вход под существующим пользователем;
    #     вход с неверным логином и паролем.

    @allure.title('Вход пользователя')
    @allure.description('Вход пользователя с уже зарегистрированными данными, с неправильным логином и неправильным паролем')
    @pytest.mark.parametrize('is_email_correct,is_passwors_correct,target_status_code,target_key,target_message', [
        [True,True,200,'success', True],
        [True,False,401,'message','email or password are incorrect'],
        [False,True,401,'message','email or password are incorrect']
    ])
    def test_user_login (self, is_email_correct, is_passwors_correct, target_status_code, target_key, target_message, user_creation_before_test_and_deletion_after_test):
        user_data = user_creation_before_test_and_deletion_after_test.copy()
        (not is_email_correct) and user_data.update({'email': 'poiuy567'+user_data.get('email')})
        (not is_passwors_correct) and user_data.update({'password': 'poiuy567'+user_data.get('password')})
        response = UsReqs.user_login(user_data)
        assert \
            (response.status_code == target_status_code) and \
            (response.json().get(target_key) == target_message)








"""
Создание пользователя:
    создать уникального пользователя;
    создать пользователя, который уже зарегистрирован;
    создать пользователя и не заполнить одно из обязательных полей.

Логин пользователя:
    вход под существующим пользователем;
    вход с неверным логином и паролем.

"""