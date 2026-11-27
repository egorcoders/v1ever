# Students API tests

Документация [Students API](http://194.87.126.16/apidocs).

## Установка

Python v10

```bash
/usr/bin/python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Запуск

```bash
python -m pytest -v --alluredir=allure-results --clean-alluredir
```

## Форматирование

```bash
python -m ruff check --fix .
python -m black .
```
