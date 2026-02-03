# Flight Routing System

Django REST Framework backend for managing airport routes in a binary tree structure.

## Setup

```bash
# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py migrate

# Start server
python manage.py runserver
```

## API Endpoints

Base URL: `http://127.0.0.1:8000/api/routes/`

---

## 1. List All Airports

**GET** `/api/routes/airports/`

**Response:**
```json
[
  {
    "id": 1,
    "name": "Airport A",
    "code": "A",
    "left_child": 2,
    "right_child": 3,
    "left_duration": 150,
    "right_duration": 250
  },
  {
    "id": 2,
    "name": "Airport B",
    "code": "B",
    "left_child": null,
    "right_child": null,
    "left_duration": null,
    "right_duration": null
  }
]
```

---

## 2. Get Airport by ID

**GET** `/api/routes/airports/1/`

**Response:**
```json
{
  "id": 1,
  "name": "Airport A",
  "code": "A",
  "left_child": 2,
  "right_child": 3,
  "left_duration": 150,
  "right_duration": 250
}
```

---

## 3. Create Airport

**POST** `/api/routes/airports/`

**Request Body:**
```json
{
  "name": "Airport D",
  "code": "D",
  "left_child": null,
  "right_child": null,
  "left_duration": null,
  "right_duration": null
}
```

**Response:**
```json
{
  "id": 4,
  "name": "Airport D",
  "code": "D",
  "left_child": null,
  "right_child": null,
  "left_duration": null,
  "right_duration": null
}
```

---

## 4. Update Airport

**PUT** `/api/routes/airports/1/`

**Request Body:**
```json
{
  "name": "Airport A Updated",
  "code": "A",
  "left_child": 2,
  "right_child": 3,
  "left_duration": 150,
  "right_duration": 250
}
```

**Response:**
```json
{
  "id": 1,
  "name": "Airport A Updated",
  "code": "A",
  "left_child": 2,
  "right_child": 3,
  "left_duration": 150,
  "right_duration": 250
}
```

---

## 5. Partial Update Airport

**PATCH** `/api/routes/airports/1/`

**Request Body:**
```json
{
  "name": "Airport A Modified"
}
```

**Response:**
```json
{
  "id": 1,
  "name": "Airport A Modified",
  "code": "A",
  "left_child": 2,
  "right_child": 3,
  "left_duration": 150,
  "right_duration": 250
}
```

---

## 6. Delete Airport

**DELETE** `/api/routes/airports/1/`

**Response:** `204 No Content`

---

## 7. Find Last Reachable Airport

**POST** `/api/routes/last-reachable/`

**Request Body:**
```json
{
  "start_airport_id": 1,
  "direction": "left"
}
```

**Response:**
```json
{
  "id": 2,
  "name": "Airport B",
  "code": "B",
  "left_child": null,
  "right_child": null,
  "left_duration": null,
  "right_duration": null
}
```

---

## 8. Find Longest Duration

**GET** `/api/routes/longest-duration/`

**Response:**
```json
{
  "airport": {
    "id": 1,
    "name": "Airport A",
    "code": "A",
    "left_child": 2,
    "right_child": 3,
    "left_duration": 150,
    "right_duration": 250
  },
  "duration": 250,
  "direction": "right"
}
```

---

## 9. Find Shortest Duration

**GET** `/api/routes/shortest-duration/`

**Response:**
```json
{
  "airport": {
    "id": 1,
    "name": "Airport A",
    "code": "A",
    "left_child": 2,
    "right_child": 3,
    "left_duration": 150,
    "right_duration": 250
  },
  "duration": 150,
  "direction": "left"
}
```

---

## Error Responses

**400 Bad Request:**
```json
{
  "field_name": ["Error message"]
}
```

**404 Not Found:**
```json
{
  "error": "Airport not found"
}
```