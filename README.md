<<<<<<< Updated upstream
=======
# Train Tickets Backend API

Mock backend для мобильного приложения покупки билетов на поезд.

Backend сделан на FastAPI. Данные хранятся in-memory и сбрасываются при перезапуске сервера.

## Быстрый запуск

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Linux / macOS:

```bash
source .venv/bin/activate
```

Установить зависимости:

```bash
pip install -r requirements.txt
```

Запустить сервер:

```bash
uvicorn app.main:app --reload
```

Swagger:

```text
http://127.0.0.1:8000/docs
```

Health check:

```text
GET http://127.0.0.1:8000/api/health
```

## Base URL для мобильной разработки

Локально:

```text
http://127.0.0.1:8000
```

Android Emulator:

```text
http://10.0.2.2:8000
```

Для телефона в одной Wi-Fi сети:

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

Далее использовать IP компьютера:

```text
http://192.168.x.x:8000
```

## Авторизация

Тестовый пользователь:

```text
username: kassir_01
password: secure_password
```

Логин:

```http
POST /api/auth/login
```

Body:

```json
{
  "username": "kassir_01",
  "password": "secure_password"
}
```

Ответ:

```json
{
  "accessToken": "mock-jwt-token",
  "tokenType": "bearer",
  "expiresIn": 3600
}
```

Для защищённых методов передавать:

```http
Authorization: Bearer mock-jwt-token
```

В Swagger нажать `Authorize` и вставить:

```text
mock-jwt-token
```

## Основные endpoint-ы

```http
GET  /api/health
POST /api/auth/login
GET  /api/auth/me

GET  /api/categories

GET  /api/trips
GET  /api/trips?departure=Москва
GET  /api/trips?destination=Казань
GET  /api/trips?departureDate=2024-05-20

GET  /api/trips/{trip_id}/seats

POST /api/bookings
GET  /api/bookings/{booking_id}
POST /api/bookings/{booking_id}/cancel
POST /api/bookings/{booking_id}/pay
```

## Основной флоу покупки

1. Авторизация:

```http
POST /api/auth/login
```

2. Получить категории:

```http
GET /api/categories
```

3. Получить список поездок:

```http
GET /api/trips
```

4. Получить места поездки:

```http
GET /api/trips/101/seats
```

5. Забронировать место:

```http
POST /api/bookings
```

Body:

```json
{
  "seatId": 505
}
```

6. Оплатить бронь:

```http
POST /api/bookings/{booking_id}/pay
```

Body:

```json
{
  "lastName": "Иванов",
  "firstName": "Иван",
  "middleName": "Иванович"
}
```

## Формат ошибок

Все ожидаемые ошибки на mock-этапе возвращаются с HTTP `400`.

Формат:

```json
{
  "code": 4001,
  "message": "Место уже занято"
}
```

Основные коды:

| Код | Значение |
|---:|---|
| 1001 | Неверный логин или пароль |
| 1002 | JWT-токен не передан |
| 1004 | JWT-токен некорректен |
| 2001 | Некорректные параметры запроса |
| 3001 | Поездка не найдена |
| 4001 | Место уже занято |
| 4002 | Место уже куплено |
| 4003 | Место не найдено |
| 5001 | Бронь не найдена |

## Справочники

Категории мест:

```text
ECONOMY  — Плацкарт
STANDARD — Купе
BUSINESS — СВ
LUXURY   — Люкс
```

Статусы мест:

```text
AVAILABLE — доступно
BOOKED    — забронировано
SOLD      — куплено
```

Статусы брони:

```text
BOOKED
PAID
CANCELLED
EXPIRED
PAYMENT_FAILED
```

## Ограничения mock-версии

- данные сбрасываются после перезапуска;
- JWT ненастоящий, используется `mock-jwt-token`;
- оплата всегда успешная;
- `expiresAt` возвращается, но автоматическое истечение брони пока не реализовано;
- настоящая БД и защита от конкурентной покупки будут добавлены позже.
>>>>>>> Stashed changes

## Авторизация

Тестовый пользователь:

```text
username: kassir_01
password: secure_password
```

Логин:

```http
POST /api/auth/login
```

Body:

```json
{
  "username": "kassir_01",
  "password": "secure_password"
}
```

Ответ:

```json
{
  "accessToken": "mock-jwt-token",
  "tokenType": "bearer",
  "expiresIn": 3600
}
```

Для защищённых методов передавать:

```http
Authorization: Bearer mock-jwt-token
```

В Swagger нажать `Authorize` и вставить:

```text
mock-jwt-token
```

## Основные endpoint-ы

```http
GET  /api/health
POST /api/auth/login
GET  /api/auth/me

GET  /api/categories

GET  /api/trips
GET  /api/trips?departure=Moscow
GET  /api/trips?destination=Kazan
GET  /api/trips?category=STANDARD

GET  /api/trips/{trip_id}/seats

POST /api/bookings
GET  /api/bookings/{booking_id}
POST /api/bookings/{booking_id}/cancel
POST /api/bookings/{booking_id}/pay
```

## Основной флоу покупки

1. Авторизация:

```http
POST /api/auth/login
```

2. Получить категории:

```http
GET /api/categories
```

3. Получить список поездок:

```http
GET /api/trips
```

4. Получить места поездки:

```http
GET /api/trips/101/seats
```

5. Забронировать место:

```http
POST /api/bookings
```

Body:

```json
{
  "seatId": 505
}
```

6. Оплатить бронь:

```http
POST /api/bookings/{booking_id}/pay
```

Body:

```json
{
  "lastName": "Иванов",
  "firstName": "Иван",
  "middleName": "Иванович"
}
```

## Формат ошибок

Все ожидаемые ошибки на mock-этапе возвращаются с HTTP `400`.

Формат:

```json
{
  "code": 4001,
  "message": "Место уже занято"
}
```

Основные коды:

| Код | Значение |
|---:|---|
| 1001 | Неверный логин или пароль |
| 1002 | JWT-токен не передан |
| 1004 | JWT-токен некорректен |
| 2001 | Некорректные параметры запроса |
| 3001 | Поездка не найдена |
| 4001 | Место уже занято |
| 4002 | Место уже куплено |
| 4003 | Место не найдено |
| 5001 | Бронь не найдена |

## Справочники

Категории мест:

```text
ECONOMY  — Плацкарт
STANDARD — Купе
BUSINESS — СВ
LUXURY   — Люкс
```

Статусы мест:

```text
AVAILABLE — доступно
BOOKED    — забронировано
SOLD      — куплено
```

Статусы брони:

```text
BOOKED
PAID
CANCELLED
EXPIRED
PAYMENT_FAILED
```

## Ограничения mock-версии

- данные сбрасываются после перезапуска;
- JWT ненастоящий, используется `mock-jwt-token`;
- оплата всегда успешная;
- `expiresAt` возвращается, но автоматическое истечение брони пока не реализовано;
- настоящая БД и защита от конкурентной покупки будут добавлены позже.