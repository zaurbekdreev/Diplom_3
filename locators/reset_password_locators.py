from selenium.webdriver.common.by import By


class ResetPasswordLocators:
    PASSWORD_FIELD_HIDDEN = By.XPATH, '//input[contains(@name, "пароль") and @type="password"]'
    PASSWORD_FIELD_EXPOSED = By.XPATH, '//input[contains(@name, "пароль") and @type="text"]'
    OTP_CODE_FIELD = By.XPATH, '//input[@type="text"]'
    SAVE_BUTTON = By.XPATH, '//button[text()="Сохранить"]'
    TOGGLE_PASS_VISIBILITY = By.XPATH, '//div[contains(@class, "input__icon")]'
