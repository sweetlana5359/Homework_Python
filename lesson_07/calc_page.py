from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CalcPage:
    URL = (
        'https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html'
        )
    DELAY_INPUT = (By.CSS_SELECTOR, '#delay')
    RESULT_SCREEN = (By.CLASS_NAME, 'screen')

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 50)

    def open_page(self):
        self.driver.get(self.URL)

    def set_delay(self, seconds):
        delay = self.driver.find_element(*self.DELAY_INPUT)
        delay.clear()
        delay.send_keys(seconds)

    def click_button(self, value):
        self.driver.find_element(By.XPATH, f'//span[text()="{value}"]').click()

    def get_result(self, expected_result):
        self.wait.until(
            EC.text_to_be_present_in_element(
                self.RESULT_SCREEN, expected_result
                )
            )
        return self.driver.find_element(*self.RESULT_SCREEN).text
