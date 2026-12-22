from selenium.webdriver.common.by import By
import allure
from selenium.webdriver.remote.webdriver import WebDriver


class CatalogePage:
    BACKPACK_BUTTON = (By.ID, 'add-to-cart-sauce-labs-backpack')
    TSHIRT_BUTTON = (By.ID, 'add-to-cart-sauce-labs-bolt-t-shirt')
    ONESIE_BUTTON = (By.ID, 'add-to-cart-sauce-labs-onesie')
    CART_BUTTON = (By.ID, 'shopping_cart_container')

    def __init__(self, driver: WebDriver) -> None:
        """Инициализирует драйвер для карточки магазина"""
        self.driver = driver

    @allure.step("Добавляет товары в корзину")
    def add_products(self) -> None:
        """Добавляет в корзину товары"""
        self.driver.find_element(*self.BACKPACK_BUTTON).click()
        self.driver.find_element(*self.TSHIRT_BUTTON).click()
        self.driver.find_element(*self.ONESIE_BUTTON).click()

    @allure.step("Переходит в корзину")
    def go_to_cart(self) -> None:
        """Переходит в корзину"""
        self.driver.find_element(*self.CART_BUTTON).click()
