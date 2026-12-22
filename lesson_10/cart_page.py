from selenium.webdriver.common.by import By
import allure
from selenium.webdriver.remote.webdriver import WebDriver


class CartPage:
    CHECKOUT_BUTTON = (By.ID, 'checkout')

    def __init__(self, driver: WebDriver) -> None:
        """Инициализирует драйвер для страницы корзины"""
        self.driver = driver

    @allure.step("Нажимает кнопку 'Checkout'")
    def click_checkout(self) -> None:
        """Нажимает кнопку и переходит на страницу формы"""
        self.driver.find_element(*self.CHECKOUT_BUTTON).click()
