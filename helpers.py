import random
import string
from faker import Faker
from reqs import OrderRequests


fake = Faker()
    


class GenerateData:

    @classmethod
    def generate_random_string(cls, length):
        letters = string.ascii_lowercase
        random_string = ''.join(random.choice(letters) for i in range(length))
        return random_string
    

    @classmethod
    def user_data_random_creation (cls, email=True, password=True, name = True ):
        data={}
        email and data.update({'email': fake.email()})
        password and data.update({'password': cls.generate_random_string(8)})
        name and data.update({'name': fake.first_name()})
        return data
    

    

class ProvideData:

    @classmethod
    def get_n_ingridients_ids (cls, n):
        response = OrderRequests.ingredients_get_data()
        data = response.json().get('data') # список словарей
        ingredients = []
        for i in range(n):
            ingredients.append(data[i].get('_id'))

        return ingredients
    

