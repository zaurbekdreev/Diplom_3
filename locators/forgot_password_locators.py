from selenium.webdriver.common.by import By


class ForgotPasswordLocators:
    EMAIL_FIELD = By.XPATH, '//input[@name="name"]'
    SUBMIT_BUTTON = By.XPATH, '//button[text()="Восстановить"]'
    AUTH_LINK = By.XPATH, '//a[text()="Войти"]'
