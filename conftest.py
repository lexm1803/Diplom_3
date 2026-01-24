import pytest
import requests
import uuid
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.chrome.service import Service as ChromeServise
from selenium.webdriver.firefox.service import Service as FirefoxServise
from pages.main_page import MainPage
from pages.login_page import LoginPage
from pages.profile_page import ProfilePage
from pages.forgot_page import ForgotPasswordPage
from pages.reset_page import ResetPasswordPage
from pages.order_feed_page import OrderFeedPage



@pytest.fixture(params=['chrome', 'firefox'])
def driver(request):
    browser_name = request.param
    driver = None
    
    if browser_name == 'chrome':
        options = ChromeOptions()
        # options.add_argument('--headless')
        options.add_argument('--no-sandbox')
        options.add_argument('--disable-dev-shm-usage')
        options.add_argument('--window-size=1920,1080')
        servise = ChromeServise(ChromeDriverManager().install())
        driver = webdriver.Chrome(options = options, service = servise)
        driver.implicitly_wait(10)
    elif browser_name == 'firefox':
        options = FirefoxOptions()
        #options.add_argument('--headless')
        options.add_argument('--with=1920')
        options.add_argument('--height=1080')
        servise = FirefoxServise(GeckoDriverManager().install())
        driver = webdriver.Firefox(options = options, service = servise)
        driver.implicitly_wait(10)

    driver.maximize_window()
    yield driver

    driver.quit()

@pytest.fixture
def profile_page(driver):
    return ProfilePage(driver)

@pytest.fixture
def login_page(driver):
    return LoginPage(driver)

@pytest.fixture
def forgot_page(driver):
    return ForgotPasswordPage(driver)

@pytest.fixture
def reset_page(driver):
    return ResetPasswordPage(driver)

@pytest.fixture
def main_page(driver):
    return MainPage(driver)

@pytest.fixture
def order_feed_page(driver):
    return OrderFeedPage(driver)

@pytest.fixture
def endpoint_url():
    base_url = 'https://stellarburgers.education-services.ru'
    urls = {
        "api_register_url": f'{base_url}/api/auth/register',
        "api_delete_url": f'{base_url}/api/auth/user'
    }
    return urls

@pytest.fixture
def generate_user_info():
    email = f'test_user{str(uuid.uuid4())[:8]}@example.com'
    password = f'password{str(uuid.uuid4())[:4]}'
    name = 'Test-Name'
    return {
        "email": email,
        "password": password,
        "name": name,
    }

@pytest.fixture
def register_user(endpoint_url, generate_user_info):
    payload = {
        "email": generate_user_info["email"],
        "password": generate_user_info["password"],
        "name": generate_user_info["name"],
    }
    response = requests.post(endpoint_url["api_register_url"], json = payload)
    if response.status_code != 200:
        raise Exception(f'Ошибка создания пользователя {response.text}')
    
    access_token = response.json().get("accessToken")
    yield {
        "email": payload["email"],
        "password": payload["password"],
        "name": payload["name"],
    }

    headers = {"Authorization": access_token}
    delete_response = requests.delete(endpoint_url["api_delete_url"], headers = headers)

    if delete_response.status_code == 201:
        print(f'Внимание! Пользователь не был удален {delete_response.text}')

@pytest.fixture(scope='function')
def autorized_user(register_user, login_page, main_page):
    login_page.open()
    login_page.wait_for_loading_to_hidden()
    login_page.enter_email(register_user['email'])
    login_page.enter_password(register_user['password'])
    login_page.wait_for_loading_to_hidden()
    login_page.click_login_button()
    main_page.wait_for_loading_to_hidden()
    return main_page
