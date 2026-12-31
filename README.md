# Автотесты API для Яндекс Самоката

Проект содержит автоматизированные тесты для проверки API учебного сервиса «Яндекс Самокат» (создание и логин курьера, создание и получение заказа).

## Стек технологий
- Python
- pytest
- requests
- Allure

## Установка зависимостей

 pip install -r requirements.txt

## Запуск тестов и генерация отчёта Allure

1. Запустить тесты с сохранением результатов:

 pytest --alluredir=allure-results

2. Сгенерировать отчёт Allure:

 allure generate allure-results -o allure-report --clean

3. Открыть отчёт в браузере:

 allure open allure-report