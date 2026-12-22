from selenium import webdriver
from lesson_10.calc_page import CalcPage
import allure


@allure.title("Сложение чисел на калькуляторе")
@allure.description(
    "Устанавливает таймер ожидания 45 секунд, "
    "складывает 7 и 8 и проверяет итоговую сумму 15"
    )
@allure.feature("Калькулятор")
@allure.severity("critical")
def test_calc():
    driver = webdriver.Chrome()
    calc_page = CalcPage(driver)
    calc_page.open_page()
    calc_page.set_delay('45')
    calc_page.click_button('7')
    calc_page.click_button('+')
    calc_page.click_button('8')
    calc_page.click_button('=')
    result = calc_page.get_result('15')
    with allure.step("Проверить, что результат равен 15"):
        assert result == '15'
    driver.quit()
