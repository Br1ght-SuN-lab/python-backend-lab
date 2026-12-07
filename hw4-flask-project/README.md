# Домашняя работа 4 — Flask-проект

Небольшой HTTP-сервер с информацией об авторе и сложением двух целых чисел.

## Запуск

Из этой директории на Linux / macOS:

```shell
make setup
make run
```

На Windows:

```powershell
python -m venv venv
venv\Scripts\python -m pip install -r requirements.txt
venv\Scripts\python server.py
```

Порт задаётся переменной `PORT` в `.env` (по умолчанию 5000).

## Маршруты

| Запрос | Результат |
|--------|-----------|
| `GET /` | Строка `My server` |
| `GET /author` | JSON с именем, курсом и возрастом автора |
| `GET /sum?a=1&b=2` | `{"sum": 3}` |
| `GET /sum` или некорректный параметр | `{"sum": null}` |

## Тесты

Linux / macOS: `make test`. Windows: `venv\Scripts\python -m pytest -v`.
