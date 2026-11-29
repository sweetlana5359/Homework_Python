from selenium.webdriver.common.by import By


class CatalogePage:
    BACKPACK_BUTTON = (By.ID, 'add-to-cart-sauce-labs-backpack')
    TSHIRT_BUTTON = (By.ID, 'add-to-cart-sauce-labs-bolt-t-shirt')
    ONESIE_BUTTON = (By.ID, 'add-to-cart-sauce-labs-onesie')
    CART_BUTTON = (By.ID, 'shopping_cart_container')

    def __init__(self, driver):
        self.driver = driver

    def add_products(self):
        self.driver.find_element(*self.BACKPACK_BUTTON).click()
        self.driver.find_element(*self.TSHIRT_BUTTON).click()
        self.driver.find_element(*self.ONESIE_BUTTON).click()

    def go_to_cart(self):
        self.driver.find_element(*self.CART_BUTTON).click()
