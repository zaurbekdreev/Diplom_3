from selenium.webdriver.common.by import By


class MainPageLocators:
    ACCOUNT = By.XPATH, '//a[@href="/account"]'
    FEED = By.XPATH, '//a[@href="/feed"]'
    CONSTRUCTOR = By.XPATH, '//a[@href="/"]'
    INGREDIENT_FIRST_BUN = By.XPATH, '//ul[contains(@class, "BurgerIngredients")][1]/a[contains(@class, "BurgerIngredient")][1]'
    INGREDIENT_FIRST_BUN_COUNTER = By.XPATH, f'{INGREDIENT_FIRST_BUN[1]}//p[contains(@class, "counter")]'
    INGREDIENT_WINDOW = By.XPATH, '//section[contains(@class, "modal_opened")]'
    INGREDIENT_WINDOW_CLOSE_BUTTON = By.XPATH, '//section[contains(@class, "modal_opened")]//button[contains(@class, "close")]'
    BURGER_CONSTRUCTOR_BASKET = By.XPATH, '//section[contains(@class, "BurgerConstructor_basket")]'
    PLACE_ORDER_BUTTON = By.XPATH, '//button[contains(text(), "Оформить заказ")]'
    ANIMATION_IN_PROGRESS = By.XPATH, '//div[@class="Modal_modal_opened__3ISw4 Modal_modal__P3_V5"]'
    ANIMATION_FINISHED = By.XPATH, '//div[@class="Modal_modal__P3_V5"]'
    ORDER_NUMBER = By.XPATH, '//h2[contains(@class, "Modal_modal__title")]'
    ORDER_WINDOW_CLOSE_BUTTON = By.XPATH, '//button[contains(@class, "close")]'
