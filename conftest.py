import allure
import pytest
from selenium import webdriver
from pages.feed_page import FeedPage
from pages.forgot_password_page import ForgotPasswordPage
from pages.login_page import LoginPage
from pages.main_page import MainPage
from pages.reset_password_page import ResetPasswordPage


@pytest.fixture(params=['chrome', 'firefox'])
def driver(request):
    width = 1920
    height = 1080
    with allure.step(f'открываем браузер {request.param}'):
        driver = webdriver.Firefox() if request.param == 'firefox' else webdriver.Chrome()
    with allure.step(f'Устанавливаем необходимое разрешение: {width}x{height}'):
        driver.set_window_size(width, height)
    yield driver
    with allure.step('Закрываем браузер'):
        driver.quit()


@pytest.fixture
def main_page(driver):
    with allure.step('Открываем главную страницу'):
        return MainPage(driver)


@pytest.fixture
def login_page(driver):
    with allure.step('Открываем страницу входа пользователя'):
        return LoginPage(driver)


@pytest.fixture
def opened_ingredient_window(driver):
    with allure.step('Открываем главную страницу'):
        main_page = MainPage(driver)
    with allure.step('Кликаем на карточку ингредиента'):
        main_page.click_on_ingredient()
    return main_page


@pytest.fixture
def forgot_password_page(driver):
    with allure.step('Открываем страницу восстановления пароля'):
        return ForgotPasswordPage(driver)


@pytest.fixture
def reset_password_page(driver):
    with allure.step('Открываем страницу восстановления пароля'):
        forgot_password_page = ForgotPasswordPage(driver)
    with allure.step('Вводим электронную почту'):
        forgot_password_page.input_email()
    with allure.step('Подтверждаем ввод'):
        forgot_password_page.submit_email()
    with allure.step('Проверяем, что страница для сброса пароля открыта'):
        forgot_password_page.check_reset_password_page_opened()
    return ResetPasswordPage(driver)


@pytest.fixture
def logged_in_user(driver):
    with allure.step('Открываем страницу входа пользователя'):
        login_page = LoginPage(driver)
    with allure.step('Вводим электронную почту'):
        login_page.input_email()
    with allure.step('Вводим пароль'):
        login_page.input_password()
    with allure.step('Подтверждаем форму'):
        login_page.submit()
    with allure.step('Убеждаемся, что пользователь авторизирован'):
        login_page.check_user_is_authorized()
    return MainPage(driver)


@pytest.fixture
def create_order(logged_in_user):
    with allure.step('Создаем заказ'):
        logged_in_user.create_order()
    with allure.step('Убеждаемся, что заказ создан'):
        logged_in_user.check_order_created()
    return logged_in_user


@pytest.fixture
def open_feed(driver):
    with allure.step('Открываем страницу заказов'):
        return FeedPage(driver)


@pytest.fixture
def feed_with_open_order_card(open_feed):
    with allure.step('Кликаем карточку заказа'):
        open_feed.click_on_order_card_with_details()
    with allure.step('Проверяем, что карточка с детализацией заказа открыта'):
        open_feed.check_order_card_details_opened()
    return open_feed


@pytest.fixture
def authorized_user_places_order(driver):
    with allure.step('Открываем страницу входа пользователя'):
        lp = LoginPage(driver)
    with allure.step('Вводим электронную почту'):
        lp.input_email()
    with allure.step('Вводим пароль'):
        lp.input_password()
    with allure.step('Нажимаем на кнопку войти'):
        lp.submit()
    with allure.step('Убеждаемся, что пользователь авторизован'):
        lp.check_user_is_authorized()

    with allure.step('Открываем страницу заказов'):
        fp = FeedPage(driver)
    with allure.step('Получаем исходное состояние счетчиков до заказа'):
        counters_before = fp.get_counter_before_order()

    with allure.step('Открываем главную страницу'):
        mp = MainPage(driver)
    with allure.step('Создаем заказ'):
        mp.create_order()
    with allure.step('Проверяем, что заказ создан'):
        mp.check_order_created()

    with allure.step('Переходим на страницу заказов'):
        fp = FeedPage(driver)
    with allure.step('Получаем состояние счетчиков после заказа'):
        counters_after = fp.get_counter_after_order()
    return fp, counters_before, counters_after
