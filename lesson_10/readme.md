# Автотесты с отчетами Allure
В данном проекте находятся автотесты на Python и Selenium для калькулятора и интернет-магазина
## Запуск тестов для формирования отчёта
```
pytest lesson_10 --alluredir=allure-results
```
## Просмотр сформированного отчёта
```
allure serve allure-results
```