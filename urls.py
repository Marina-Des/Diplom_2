

class Urls:

    main = 'https://stellarburgers.education-services.ru'
    main_api = f'{main}/api'



    user_creation_ep = f'{main_api}/auth/register'  # POST

    user_authorization_ep = f'{main_api}/auth/login'  # POST
    user_registration_ep = f'{main_api}/auth/register'  # POST
    user_logout_ep = f'{main_api}/auth/logout'  # POST
    user_token_refresh_ep = f'{main_api}/auth/token'  # POST

    user_data_get_ep = f'{main_api}/auth/user'  # GET
    user_data_update_ep = f'{main_api}/auth/user'  # PATCH
    user_deletion_ep = f'{main_api}/auth/user'  # DELETE


    password_reset_req_ep = f'{main_api}/password-reset'  # POST
    password_reset_save_ep = f'{main_api}/password-reset/reset'  # POST


    order_creation_ep = f'{main_api}/orders' # POST
    orders_get_all_ep = f'{main_api}/orders/all'  # GET
    orders_get_user_ep = f'{main_api}/orders'  # GET


    ingredients_get_data_ep = f'{main_api}/ingredients'  # GET