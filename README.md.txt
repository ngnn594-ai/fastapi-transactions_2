# 💰 Transactions API (FastAPI + SQLite)

Учебный backend-проект для управления финансовыми транзакциями.

Реализует CRUD, фильтрацию, статистику, импорт/экспорт CSV, валидацию и обработку ошибок.

---

## 🚀 Запуск проекта

### 1. Установка зависимостей

```bash
pip install -r requirements.txt
2. Запуск сервера
uvicorn app.main:app --reload

После запуска:

http://127.0.0.1:8000/docs
📦 Функционал API
📌 Transactions
Метод	Endpoint	Описание
POST	/transactions	Создать транзакцию
GET	/transactions	Получить все транзакции (с фильтрами)
GET	/transactions/{id}	Получить транзакцию по ID
PATCH	/transactions/{id}	Обновить транзакцию
DELETE	/transactions/{id}	Удалить транзакцию
📊 Statistics
GET /transactions/stats

Возвращает:

totalIncome
totalExpense
balance
📤 Export
GET /transactions/export

Экспортирует все транзакции в CSV файл.

📥 Import
POST /transactions/import

Загрузка CSV файла.

Поддерживаемые поля:
type, amount, category, date, comment
🔍 Фильтрация
GET /transactions?category=food&date_from=2025-01-01&date_to=2025-12-31
🧪 Тестирование

Запуск тестов:

pytest -v

Всего тестов: 14

📂 Структура проекта
app/
│
├── main.py              # точка входа FastAPI
├── router/             # HTTP маршруты
├── service/            # бизнес-логика
├── databese.py         # работа с SQLite
├── sheams/             # Pydantic схемы
├── auth.py             # API key авторизация (если включена)
│
tests/
└── test_.py            # тесты
📌 Поля транзакции
id          int
type        income | expense
amount      float > 0
category    string
date        YYYY-MM-DD
comment     string
⚠️ Обработка ошибок

Проект обрабатывает:

❌ пустой JSON
❌ неверный формат даты
❌ битый CSV файл
❌ отсутствие обязательных полей
❌ несуществующий ID
❌ повторный импорт (логируется)
🧾 Пример запроса (curl)
Создание транзакции
curl -X POST http://127.0.0.1:8000/transactions \
-H "Content-Type: application/json" \
-d '{
  "type": "income",
  "amount": 1000,
  "category": "salary",
  "date": "2025-01-01",
  "comment": "test"
}'
Получить список
curl http://127.0.0.1:8000/transactions
Статистика
curl http://127.0.0.1:8000/transactions/stats
Удаление
curl -X DELETE http://127.0.0.1:8000/transactions/1
📊 Sample data

Для тестирования можно использовать CSV:

type,amount,category,date,comment
income,50000,salary,2025-01-10,January salary
expense,1500,food,2025-01-11,Groceries
expense,800,transport,2025-01-12,Taxi
🔐 API Key (если включён)

Некоторые endpoints могут требовать заголовок:

X-API-Key: secret123
👨‍💻 Автор dimaru u ana_лъ_tus