from data import EMAIL
from locators.forgot_password_locators import ForgotPasswordLocators
from locators.reset_password_locators import ResetPasswordLocators
from pages.base_page import BasePage
from service import stellar_burgers


class ForgotPasswordPage(BasePage):

    def __init__(self, *args):
        super().__init__(*args)
        self.open_url(stellar_burgers.forgot_password)

    def input_email(self):
        self.find(ForgotPasswordLocators.EMAIL_FIELD).send_keys(EMAIL)

    def submit_email(self):
        self.click(ForgotPasswordLocators.SUBMIT_BUTTON)

    def check_reset_password_page_opened(self):
        self.find(ResetPasswordLocators.PASSWORD_FIELD_HIDDEN)
        return self.print_current_url() == stellar_burgers.reset_password
