from data import EMAIL, PASSWORD
from locators.login_page_locators import LoginPageLocators
from pages.base_page import BasePage
from service import stellar_burgers


class LoginPage(BasePage):

    def __init__(self, *args):
        super().__init__(*args)
        self.open_url(stellar_burgers.login)

    def click_on_registration(self):
        self.click(LoginPageLocators.REGISTRATION_LINK)

    def check_registration_page_is_open(self):
        return self.print_current_url() == stellar_burgers.register

    def click_on_forgot_password(self):
        self.click(LoginPageLocators.FORGOT_PASSWORD_LINK)

    def check_forgot_password_page_is_open(self):
        return self.print_current_url() == stellar_burgers.forgot_password

    def input_email(self):
        self.find(LoginPageLocators.EMAIL_FIELD).send_keys(EMAIL)

    def input_password(self):
        self.find(LoginPageLocators.PASSWORD_FIELD_HIDDEN).send_keys(PASSWORD)

    def submit(self):
        self.click(LoginPageLocators.SUBMIT_BUTTON)

    def check_user_is_authorized(self):
        return bool(self.find(LoginPageLocators.CONSTRUCTOR_PAGE_TITLE))
