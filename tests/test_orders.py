import pytest
import allure

from reqs import OrderRequests, UserRequests
from helpers import ProvideData




class TestOrders:


    # Создание заказа:  c авторизацией
    #     с ингредиентами;
    #     без ингредиентов;
    #     с неверным хешем ингредиентов.

    @pytest.mark.parametrize('is_ingr1,is_ingr2,is_ingr3_incorrect,target_status_code,target_key,target_message', [
        [True, True, False, 200, 'success', True],  # with correct ingridients
        [False, False, False, 400, 'message', 'Ingredient ids must be provided'],  # without ingridients
        [True, True, True, 500, "",""] # with incorrect ingredient
    ])
    @allure.title('Создание заказа с авторизацией')
    @allure.description('Создание заказа с авторизацией и разным набором данных: с существующими ингредиентами, без ингредиентов, с несуществующим ингредиентом')
    def test_order_creation_with_authorization(self, user_creation_before_test_and_deletion_after_test, is_ingr1, is_ingr2, is_ingr3_incorrect, target_status_code, target_key, target_message):
        user_data = user_creation_before_test_and_deletion_after_test
        response_login = UserRequests.user_login(user_data)

        ingredients_data = ProvideData.get_n_ingridients_ids(3)
        ingredients=[]
        is_ingr1 and ingredients.append(ingredients_data[0])
        is_ingr2 and ingredients.append(ingredients_data[1])
        is_ingr3_incorrect and ingredients.append(ingredients_data[2]+'zxcvbn67894')
        bearer = response_login.json().get('accessToken')

        response_order = OrderRequests.order_creation(accessToken=bearer, ingredients= ingredients)
        assert \
            (response_order.status_code == target_status_code) and \
            ((response_order.status_code == 500) or (response_order.json().get(target_key)==target_message))



    # Создание заказа: без авторизации

    #     с ингредиентами;
    #     без ингредиентов;
    #     с неверным хешем ингредиентов.


    @pytest.mark.parametrize('is_ingr1,is_ingr2,is_ingr3_incorrect,target_status_code,target_key,target_message', [
        [True, True, False, 200, 'success', True],  # with correct ingridients
        [False, False, False, 400, 'message', 'Ingredient ids must be provided'],  # without ingridients
        [True, True, True, 500, "",""] # with incorrect ingredient
    ])
    @allure.title('Создание заказа без авторизации')
    @allure.description('Создание заказа без авторизации и разным набором данных: с существующими ингредиентами, без ингредиентов, с несуществующим ингредиентом')
    def test_order_creation_without_authorization(self, is_ingr1, is_ingr2, is_ingr3_incorrect, target_status_code, target_key, target_message):

        ingredients_data = ProvideData.get_n_ingridients_ids(3)
        ingredients=[]
        is_ingr1 and ingredients.append(ingredients_data[0])
        is_ingr2 and ingredients.append(ingredients_data[1])
        is_ingr3_incorrect and ingredients.append(ingredients_data[2]+'zxcvbn67894')

        response_order = OrderRequests.order_creation(ingredients= ingredients)
        assert \
            (response_order.status_code == target_status_code) and \
            ((response_order.status_code == 500) or (response_order.json().get(target_key)==target_message))





"""
Создание заказа:
    с авторизацией;
    без авторизации;

    с ингредиентами;
    без ингредиентов;
    с неверным хешем ингредиентов.
"""