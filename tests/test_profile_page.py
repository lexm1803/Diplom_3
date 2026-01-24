import allure
import pytest
from pages.main_page import MainPage
from pages.login_page import LoginPage
from pages.profile_page import ProfilePage


@allure.feature('Личный кабинет')
class TestProfile:
    
    @allure.title('Переход по клику на "Личный кабинет"')
    def test_open_profile_page(self, login_page: LoginPage, profile_page: ProfilePage, main_page: MainPage, register_user):

        with allure.step('Открыть страницу авторизации'):
            login_page.open()
            login_page.wait_for_loading_to_hidden()
        
        with allure.step('Заполнить форму авторизации, осуществить клик по кнопке "Войти"'):
            login_page.enter_email(register_user['email'])
            login_page.enter_password(register_user['password'])
            login_page.click_login_button()

        with allure.step('Проверить, что страница конструктора открыта'):
            main_page.wait_for_loading_to_hidden()
            assert main_page.get_title() == "Соберите бургер", 'Страница конструктора не открыта'

        with allure.step('Осуществить клик на кнопку "Личный кабинет'):
            main_page.go_to_profile()
            profile_page.wait_for_loading_to_hidden()
        
        with allure.step('Проверить, что страница профиля открыта'):
            assert profile_page.is_on_profile_page(), 'Не осуществлен переход на страницу профиля'

    @allure.title('Переход в раздел "История заказов"')
    def test_open_order_hystery_page(self, profile_page: ProfilePage, autorized_user: MainPage):
        with allure.step('Предусловие. Авторизоваться на стенде под пользователем'):
            main_page = autorized_user

        with allure.step('Проверить, что страница конструктора открыта'):
            main_page.wait_for_loading_to_hidden()
            assert main_page.get_title() == "Соберите бургер", 'Страница конструктора не открыта'

        with allure.step('Осуществить клик на кнопку "Личный кабинет'):
            main_page.go_to_profile()
            profile_page.wait_for_loading_to_hidden()
        
        with allure.step('Проверить, что страница профиля открыта'):
            assert profile_page.is_on_profile_page(), 'Не осуществлен переход на страницу профиля'

        with allure.step('Перейти в раздел "История заказов"'):
            profile_page.click_history_order_link()
            profile_page.wait_for_loading_to_hidden()

        with allure.step('Проверить, что раздел "История заказов" открыт'):
            assert profile_page.is_on_history_order_page(), 'Не осуществлен переход на раздел "История заказов"'


    @allure.title('Выход из аккаунта')
    def test_exit_profile(self, login_page: LoginPage, autorized_user: MainPage, profile_page: ProfilePage):
        with allure.step('Предусловие. Авторизоваться на стенде под пользователем'):
            main_page = autorized_user

        with allure.step('Проверить, что страница конструктора открыта'):
            main_page.wait_for_loading_to_hidden()
            assert main_page.get_title() == "Соберите бургер", 'Страница конструктора не открыта'

        with allure.step('Осуществить клик на кнопку "Личный кабинет'):
            main_page.go_to_profile()
            profile_page.wait_for_loading_to_hidden()
        
        with allure.step('Проверить, что страница профиля открыта'):
            assert profile_page.is_on_profile_page(), 'Не осуществлен переход на страницу профиля'
            profile_page.wait_for_loading_to_hidden()

        with allure.step('Осуществить клик по кнопке "Выход"'):
            profile_page.click_log_out_link()
            login_page.wait_for_loading_to_hidden()
            assert login_page.is_on_login_page(), 'Не осуществлен переход на страницу авторизации'
