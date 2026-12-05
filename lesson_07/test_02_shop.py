from selenium import webdriver
from login_page import LoginPage
from cataloge_page import CatalogePage
from cart_page import CartPage
from order_page import OrderPage


def test_shop():
    driver = webdriver.Firefox()
    try:
        login_page = LoginPage(driver)
        login_page.open_page()
        login_page.login('standard_user', 'secret_sauce')
        cataloge_page = CatalogePage(driver)
        cataloge_page.add_products()
        cataloge_page.go_to_cart()
        cart_page = CartPage(driver)
        cart_page.click_checkout()
        order_page = OrderPage(driver)
        order_page.fill_form('Anna', 'Black', '11223344')
        total_text = order_page.get_total()
    finally:
        driver.quit()
    assert '$58.29' in total_text
