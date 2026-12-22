from selenium.webdriver.common.by import By
import allure
from selenium.webdriver.remote.webdriver import WebDriver


class OrderPage:
    FIRST_NAME_INPUT = (By.ID, 'first-name')
    LAST_NAME_INPUT = (By.ID, 'last-name')
    POSTAL_CODE_INPUT = (By.ID, 'postal-code')
    CONTINUE_BUTTON = (By.CLASS_NAME, 'submit-button')
    TOTAL_LABEL = (By.CLASS_NAME, 'summary_total_label')

    def __init__(self, driver: WebDriver) -> None:
        """Инициализирует драйвер для страницы заполнения данных"""
        self.driver = driver

    @allure.step("Заполняет форму данными")
    def fill_form(
            self, first_name: str, last_name: str, postal_code: str
            ) -> None:
        """Заполняет поля имени, фамилии и почтового индекса"""
        input_first_name = self.driver.find_element(*self.FIRST_NAME_INPUT)
        input_first_name.send_keys(first_name)
        input_last_name = self.driver.find_element(*self.LAST_NAME_INPUT)
        input_last_name.send_keys(last_name)
        input_postal_code = self.driver.find_element(*self.POSTAL_CODE_INPUT)
        input_postal_code.send_keys(postal_code)
        self.driver.find_element(*self.CONTINUE_BUTTON).click()

    @allure.step("Возвращает результат")
    def get_total(self) -> str:
        """Возвращает итоговую сумму заказа"""
        return self.driver.find_element(*self.TOTAL_LABEL).text
