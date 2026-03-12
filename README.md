# Distributed Rate Limiter 

A **Distributed Rate Limiting System** built using **Python, Flask, and Redis** to control API traffic and prevent abuse in distributed systems.

This project demonstrates how large-scale systems like **API gateways, cloud platforms, and microservices** enforce request limits across multiple servers.

---

##  Problem Statement

Modern APIs must protect themselves from:

* API abuse
* DDoS attacks
* Excessive traffic from a single user
* Resource exhaustion

A **rate limiter** ensures that a user can only send a limited number of requests within a defined time window.

Example:

User can make **5 requests per minute**.
If they exceed this limit → the request is blocked.

---

##  System Architecture

```
Client Request
      |
      v
+-------------------+
| Flask API Server  |
+-------------------+
      |
      v
+-------------------+
| Rate Limiter Logic|
+-------------------+
      |
      v
+-------------------+
| Redis (Counter)   |
+-------------------+
```

### Flow

1. Client sends API request
2. Flask server receives request
3. Rate limiter checks Redis counter
4. If limit not exceeded → request allowed
5. If limit exceeded → request blocked

---

##  Tech Stack

* **Python**
* **Flask** (API framework)
* **Redis** (in-memory datastore)
* **Git & GitHub**

---

##  Project Structure

```
distributed-rate-limiter/
│
├── app.py              # Flask API server
├── rate_limiter.py     # Rate limiting logic
├── requirements.txt    # Project dependencies
├── README.md           # Project documentation
└── LICENSE
```

---

##  How to Run the Project

### 1️. Clone the repository

```
git clone https://github.com/Sruthi2028/Distributed-rate-limiter.git
cd Distributed-rate-limiter
```

---

### 2️. Install dependencies

```
pip install -r requirements.txt
```

---

### 3️. Start Redis server

```
redis-server
```

---

### 4️. Run the Flask API

```
python app.py
```

---

##  Test the API

Open browser:

```
http://localhost:5000/api?user=test
```

or using curl:

```
curl http://localhost:5000/api?user=test
```

---

### Example Response

```
{
 "status": "allowed"
}
```

If request limit exceeded:

```
{
  "status": "blocked"
}
```
```
