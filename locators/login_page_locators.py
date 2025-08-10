from selenium.webdriver.common.by import By


class LoginPageLocators:
    EMAIL_FIELD = By.XPATH, '//input[@name="name"]'
    PASSWORD_FIELD_HIDDEN = By.XPATH, '//input[@name="Пароль" and @type="password"]'
    PASSWORD_FIELD_EXPOSED = By.XPATH, '//input[@name="Пароль" and @type="text"]'
    SUBMIT_BUTTON = By.XPATH, '//button[contains(text(), "Войти")]'
    REGISTRATION_LINK = By.XPATH, '//a[contains(@href, "/register")]'
    FORGOT_PASSWORD_LINK = By.XPATH, '//a[contains(@href, "/forgot-password")]'
    LAYOUT = By.XPATH, '//div[@class="Modal_modal_overlay__x2ZCr"]'
    CONSTRUCTOR_PAGE_TITLE = By.XPATH, '//h1[contains(text(), "Соберите бургер")]'
