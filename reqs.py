import requests
import allure

from urls import Urls


class UserRequests:


    @classmethod
    @allure.step('Запрос на создание аккаунта')
    def user_creation(cls, user_data):
        response = requests.post(Urls.user_creation_ep, user_data)
        return response


    @classmethod
    @allure.step('Запрос на удаление аккаунта')
    def user_deletion(cls, user_data, accessToken):
        response = requests.delete(Urls.user_deletion_ep, data = user_data, headers={"Authorization": accessToken})
        return response


    @classmethod
    @allure.step('Запрос на создание аккаунта')
    def user_login(cls, user_data):
        response = requests.post(Urls.user_authorization_ep, data = user_data, timeout=10)
        return response




class OrderRequests:

    @classmethod
    @allure.step('Запрос на создание заказа')
    def order_creation(cls, accessToken=None, ingredients=[]):
        order_headers={}
        accessToken and order_headers.update({'Authorization': accessToken})
        order_data = {}
        ingredients and order_data.update({'ingredients': ingredients})
        response = requests.post(Urls.order_creation_ep, headers=order_headers, data = order_data)
        return response


    @classmethod
    @allure.step('Запрос на получение данных об ингридиентах')
    def ingredients_get_data(cls):
        response = requests.get(Urls.ingredients_get_data_ep)
        return response
