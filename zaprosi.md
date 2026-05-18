# Тела запросов @body.json можно смотреть на http://127.0.0.1:8000/docs#



### /api/auth/login


```
curl -X 'POST'   'http://127.0.0.1:8000/api/auth/login'   -H 'accept: application/json'   -H 'Content-Type: application/json'   -d @body.json 

{"accessToken":"eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxIiwidXNlcm5hbWUiOiJrYXNzaXJfMDEiLCJleHAiOjE3NzkxMDc2MTV9.5XLNlD8ne9ZMGYUKV9HuIb4WQjXk6SqUrQ7qLuAMvh8","tokenType":"bearer","expiresIn":3600}
```

---

### /api/auth/me

```
curl -X 'GET'   'http://127.0.0.1:8000/api/auth/me'   -H 'accept: application/json' -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxIiwidXNlcm5hbWUiOiJrYXNzaXJfMDEiLCJleHAiOjE3NzkxMDc2MTV9.5XLNlD8ne9ZMGYUKV9HuIb4WQjXk6SqUrQ7qLuAMvh8"

{"id":1,"username":"kassir_01"}
```

---

### /api/categories

```
curl -X 'GET'   'http://127.0.0.1:8000/api/categories'   -H 'accept: application/json' -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxIiwidXNlcm5hbWUiOiJrYXNzaXJfMDEiLCJleHAiOjE3NzkxMDc2MTV9.5XLNlD8ne9ZMGYUKV9HuIb4WQjXk6SqUrQ7qLuAMvh8"

[{"code":"ECONOMY","name":"Плацкарт"},{"code":"STANDARD","name":"Купе"},{"code":"BUSINESS","name":"СВ"},{"code":"LUXURY","name":"Люкс"}]
```

---

### /api/trips

```
curl -X 'GET'   'http://127.0.0.1:8000/api/trips'   -H 'accept: application/json' -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxIiwidXNlcm5hbWUiOiJrYXNzaXJfMDEiLCJleHAiOjE3NzkxMDc2MTV9.5XLNlD8ne9ZMGYUKV9HuIb4WQjXk6SqUrQ7qLuAMvh8"


[{"id":101,"trainNumber":"052A","departure":"Moscow","destination":"Saint Petersburg","departureTime":"2024-05-20T10:00:00Z","arrivalTime":"2024-05-20T18:00:00Z","availableSeatsCount":3,"minPrice":1500.0,"maxPrice":2500.0,"availableCategories":["ECONOMY","STANDARD"]},{"id":102,"trainNumber":"104B","departure":"Moscow","destination":"Kazan","departureTime":"2024-05-21T09:00:00Z","arrivalTime":"2024-05-21T20:00:00Z","availableSeatsCount":3,"minPrice":1800.0,"maxPrice":6200.0,"availableCategories":["ECONOMY","LUXURY","STANDARD"]},{"id":103,"trainNumber":"777C","departure":"Saint Petersburg","destination":"Moscow","departureTime":"2024-05-22T12:00:00Z","arrivalTime":"2024-05-22T20:00:00Z","availableSeatsCount":2,"minPrice":1600.0,"maxPrice":4500.0,"availableCategories":["BUSINESS","ECONOMY"]}]
```

---

### /api/trips/{trip_id}/seats (trip_id=101)

```
curl -X 'GET'   'http://127.0.0.1:8000/api/trips/101/seats'   -H 'accept: application/json' -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxIiwidXNlcm5hbWUiOiJrYXNzaXJfMDEiLCJleHAiOjE3NzkxMDc2MTV9.5XLNlD8ne9ZMGYUKV9HuIb4WQjXk6SqUrQ7qLuAMvh8"


{"tripId":101,"groups":[{"category":"ECONOMY","categoryName":"Плацкарт","seats":[{"id":507,"carriageNumber":"8","seatNumber":"21","price":1500.0,"category":"ECONOMY","status":"AVAILABLE"}]},{"category":"STANDARD","categoryName":"Купе","seats":[{"id":505,"carriageNumber":"5","seatNumber":"12","price":2500.0,"category":"STANDARD","status":"AVAILABLE"},{"id":506,"carriageNumber":"5","seatNumber":"13","price":2500.0,"category":"STANDARD","status":"AVAILABLE"}]},{"category":"BUSINESS","categoryName":"СВ","seats":[{"id":508,"carriageNumber":"1","seatNumber":"2","price":5000.0,"category":"BUSINESS","status":"SOLD"}]}]}
```

---

### /api/bookings

```
curl -X POST   'http://127.0.0.1:8000/api/bookings'   -H 'accept: application/json' -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxIiwidXNlcm5hbWUiOiJrYXNzaXJfMDEiLCJleHAiOjE3NzkxMDc2MTV9.5XLNlD8ne9ZMGYUKV9HuIb4WQjXk6SqUrQ7qLuAMvh8" -H 'Content-Type: application/json' -d @body.json 

{"id":1,"seatId":505,"status":"BOOKED","expiresAt":"2026-05-18T11:51:00Z","ticket":{"tripId":101,"trainNumber":"052A","departure":"Moscow","destination":"Saint Petersburg","departureTime":"2024-05-20T10:00:00Z","arrivalTime":"2024-05-20T18:00:00Z","carriageNumber":"5","seatNumber":"12","category":"STANDARD","price":2500.0}}
```

---

### /bookings/{booking_id}/pay (booking_id=1)

```
curl -X POST   'http://127.0.0.1:8000/api/bookings/1/pay'   -H 'accept: application/json' -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxIiwidXNlcm5hbWUiOiJrYXNzaXJfMDEiLCJleHAiOjE3NzkxMDc2MTV9.5XLNlD8ne9ZMGYUKV9HuIb4WQjXk6SqUrQ7qLuAMvh8" -H 'Content-Type: application/json' -d @body.json 

{"status":"SUCCESS","bookingId":1,"message":"Оплата прошла успешно"}
```

---


