# CSRF_Comments

## Описание
Формы без {% csrf_token %}.

## Запуск
```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver 8049
```
Откройте http://127.0.0.1:8049/

Порт: 8049
Тема: Отсутствует CSRF защита
