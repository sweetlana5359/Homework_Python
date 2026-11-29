from selenium import webdriver
from calc_page import CalcPage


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
    assert result == '15'
    driver.quit()
