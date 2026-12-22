from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import allure
from selenium.webdriver.remote.webdriver import WebDriver


class CalcPage:
    URL = (
        'https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html'
        )
    DELAY_INPUT = (By.CSS_SELECTOR, '#delay')
    RESULT_SCREEN = (By.CLASS_NAME, 'screen')

    def __init__(self, driver: WebDriver) -> None:
        """Инициализирует драйвер и ожидание для страницы калькулятора"""
        self.driver = driver
        self.wait = WebDriverWait(driver, 50)

    @allure.step("Открыть страницу калькулятора")
    def open_page(self) -> None:
        """Открывает страницу браузера"""
        self.driver.get(self.URL)

    @allure.step("Вводит значение {seconds} в поле задержки")
    def set_delay(self, seconds: str) -> None:
        """Устанавливает время задержки в секундах"""
        delay = self.driver.find_element(*self.DELAY_INPUT)
        delay.clear()
        delay.send_keys(seconds)

    @allure.step("Нажимает кнопку {value}")
    def click_button(self, value: str) -> None:
        """Нажимает на кнопку с указанным значением"""
        self.driver.find_element(By.XPATH, f'//span[text()="{value}"]').click()

    @allure.step("Выдает результат")
    def get_result(self, expected_result: str) -> str:
        """Ожидает появления результата и возвращает его"""
        self.wait.until(
            EC.text_to_be_present_in_element(
                self.RESULT_SCREEN, expected_result
                )
            )
        return self.driver.find_element(*self.RESULT_SCREEN).text
