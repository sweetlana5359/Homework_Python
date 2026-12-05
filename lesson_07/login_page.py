from selenium.webdriver.common.by import By


class LoginPage:
    URL = 'https://www.saucedemo.com/'
    USER_INPUT = (By.ID, 'user-name')
    PASSWORD_INPUT = (By.ID, 'password')
    SUBMIT_BUTTON = (By.CLASS_NAME, 'submit-button')

    def __init__(self, driver):
        self.driver = driver

    def open_page(self):
        self.driver.get(self.URL)

    def login(self, username, password):
        user_input = self.driver.find_element(*self.USER_INPUT)
        user_input.send_keys(username)
        password_input = self.driver.find_element(*self.PASSWORD_INPUT)
        password_input.send_keys(password)
        self.driver.find_element(*self.SUBMIT_BUTTON).click()
