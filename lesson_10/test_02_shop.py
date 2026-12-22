from selenium import webdriver
from lesson_10.login_page import LoginPage
from lesson_10.cataloge_page import CatalogePage
from lesson_10.cart_page import CartPage
from lesson_10.order_page import OrderPage
import allure


@allure.title("Добавление товаров в корзину")
@allure.description(
    "Авторизация на сайте, добавление нужных товаров в корзину, "
    "заполнение полей формы, проверка итоговой суммы, равной '$58.29'"
    )
@allure.feature("Интернет-магазин")
@allure.severity("critical")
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
    with allure.step("Проверить, что результат равен $58.29"):
        assert '$58.29' in total_text
