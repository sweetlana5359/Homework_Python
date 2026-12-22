from selenium.webdriver.common.by import By
import allure
from selenium.webdriver.remote.webdriver import WebDriver


class LoginPage:
    URL = 'https://www.saucedemo.com/'
    USER_INPUT = (By.ID, 'user-name')
    PASSWORD_INPUT = (By.ID, 'password')
    SUBMIT_BUTTON = (By.CLASS_NAME, 'submit-button')

    def __init__(self, driver: WebDriver) -> None:
        """Инициализирует драйвер для страницы магазина"""
        self.driver = driver

    @allure.step("Открывает страницу магазина")
    def open_page(self) -> None:
        """Открывает страницу браузера"""
        self.driver.get(self.URL)

    @allure.step("Вводит данные для авторизации")
    def login(self, username: str, password: str) -> None:
        """Вводит данные для логина и пароля"""
        user_input = self.driver.find_element(*self.USER_INPUT)
        user_input.send_keys(username)
        password_input = self.driver.find_element(*self.PASSWORD_INPUT)
        password_input.send_keys(password)
        self.driver.find_element(*self.SUBMIT_BUTTON).click()
