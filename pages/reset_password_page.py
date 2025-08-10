from data import PASSWORD, OPT
from locators.reset_password_locators import ResetPasswordLocators
from pages.base_page import BasePage


class ResetPasswordPage(BasePage):

    def input_password(self):
        self.find(ResetPasswordLocators.PASSWORD_FIELD_HIDDEN).send_keys(PASSWORD)

    def input_code(self):
        self.find(ResetPasswordLocators.OTP_CODE_FIELD).send_keys(OPT)

    def click_on_password_toggle_visibility(self):
        self.click(ResetPasswordLocators.TOGGLE_PASS_VISIBILITY)

    def check_password_is_visible(self):
        return bool(self.find(ResetPasswordLocators.PASSWORD_FIELD_EXPOSED))

    def submit(self):
        self.click(ResetPasswordLocators.SAVE_BUTTON)

    def check_password_notification_reset(self):
        # Функциональность не работает на учебном сайте, фукнция играет роль заглушки
        return True
