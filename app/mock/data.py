MOCK_TOKEN = "mock-jwt-token"
ACCESS_TOKEN_EXPIRES_IN = 3600


MOCK_USER = {
    "id": 1,
    "username": "kassir_01",
    "password": "secure_password",
}


CATEGORIES = [
    {
        "code": "ECONOMY",
        "name": "Плацкарт",
    },
    {
        "code": "STANDARD",
        "name": "Купе",
    },
    {
        "code": "BUSINESS",
        "name": "СВ",
    },
    {
        "code": "LUXURY",
        "name": "Люкс",
    },
]


TRIPS = [
    {
        "id": 101,
        "trainNumber": "052A",
        "departure": "Moscow",
        "destination": "Saint Petersburg",
        "departureTime": "2024-05-20T10:00:00Z",
        "arrivalTime": "2024-05-20T18:00:00Z",
    },
    {
        "id": 102,
        "trainNumber": "104B",
        "departure": "Moscow",
        "destination": "Kazan",
        "departureTime": "2024-05-21T09:00:00Z",
        "arrivalTime": "2024-05-21T20:00:00Z",
    },
    {
        "id": 103,
        "trainNumber": "777C",
        "departure": "Saint Petersburg",
        "destination": "Moscow",
        "departureTime": "2024-05-22T12:00:00Z",
        "arrivalTime": "2024-05-22T20:00:00Z",
    },
]


SEATS = [
    {
        "id": 505,
        "tripId": 101,
        "carriageNumber": "5",
        "seatNumber": "12",
        "price": 2500.0,
        "category": "STANDARD",
        "status": "AVAILABLE",
    },
    {
        "id": 506,
        "tripId": 101,
        "carriageNumber": "5",
        "seatNumber": "13",
        "price": 2500.0,
        "category": "STANDARD",
        "status": "AVAILABLE",
    },
    {
        "id": 507,
        "tripId": 101,
        "carriageNumber": "8",
        "seatNumber": "21",
        "price": 1500.0,
        "category": "ECONOMY",
        "status": "AVAILABLE",
    },
    {
        "id": 508,
        "tripId": 101,
        "carriageNumber": "1",
        "seatNumber": "2",
        "price": 5000.0,
        "category": "BUSINESS",
        "status": "SOLD",
    },
    {
        "id": 601,
        "tripId": 102,
        "carriageNumber": "3",
        "seatNumber": "7",
        "price": 1800.0,
        "category": "ECONOMY",
        "status": "AVAILABLE",
    },
    {
        "id": 602,
        "tripId": 102,
        "carriageNumber": "4",
        "seatNumber": "15",
        "price": 3200.0,
        "category": "STANDARD",
        "status": "AVAILABLE",
    },
    {
        "id": 603,
        "tripId": 102,
        "carriageNumber": "1",
        "seatNumber": "1",
        "price": 6200.0,
        "category": "LUXURY",
        "status": "AVAILABLE",
    },
    {
        "id": 701,
        "tripId": 103,
        "carriageNumber": "6",
        "seatNumber": "18",
        "price": 1600.0,
        "category": "ECONOMY",
        "status": "AVAILABLE",
    },
    {
        "id": 702,
        "tripId": 103,
        "carriageNumber": "2",
        "seatNumber": "5",
        "price": 4500.0,
        "category": "BUSINESS",
        "status": "BOOKED",
    },
    {
        "id": 703,
        "tripId": 103,
        "carriageNumber": "2",
        "seatNumber": "6",
        "price": 4500.0,
        "category": "BUSINESS",
        "status": "AVAILABLE",
    },
]


BOOKINGS = []
NEXT_BOOKING_ID = 1