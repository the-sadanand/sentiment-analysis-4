
# Sentiment Monitoring Platform

A real-time sentiment analytics platform built with a microservices architecture using FastAPI, React, and Docker. The system ingests text data, performs sentiment analysis, aggregates metrics, and displays live analytics on a dashboard.

---

## 🚀 Features

* Real-time sentiment ingestion
* NLP sentiment analysis (TextBlob)
* Aggregated sentiment metrics
* Live dashboard with charts
* Microservices architecture
* Dockerized services
* Automated data generator (worker)
* REST API endpoints
* Live feed of recent messages

---

## 🧱 Tech Stack

**Backend**

* FastAPI
* SQLAlchemy
* TextBlob NLP

**Frontend**

* React
* Vite
* Recharts

**Infrastructure**

* Docker
* Docker Compose

---

## 📂 Project Structure

```
sentiment-platform/
│
├── docker-compose.yml
├── .gitignore
├── .dockerignore
│
├── backend/
│   ├── Dockerfile
│   ├── requirements.txt
│   ├── main.py
│   ├── config.py
│   ├── api/routes.py
│   ├── models/db.py
│   └── services/
│       ├── sentiment_analyzer.py
│       ├── aggregator.py
│       └── alerting.py
│
├── worker/
│   ├── Dockerfile
│   ├── requirements.txt
│   ├── worker.py
│   └── processor.py
│
├── ingester/
│   ├── Dockerfile
│   ├── requirements.txt
│   └── ingester.py
│
└── frontend/
    ├── Dockerfile
    ├── package.json
    ├── vite.config.js
    ├── index.html
    └── src/
        ├── App.jsx
        ├── main.jsx
        ├── services/api.js
        └── components/
            ├── Dashboard.jsx
            ├── SentimentChart.jsx
            ├── DistributionChart.jsx
            └── LiveFeed.jsx
```

---

## ⚙️ Setup & Run

### 1️⃣ Prerequisites

* Docker
* Docker Compose

---

### 2️⃣ Clone repository

```
git clone <repo-url>
cd sentiment-platform
```

---

### 3️⃣ Build & run all services

```
docker-compose up --build
```

---

### 4️⃣ Access services

**Frontend Dashboard**

```
http://localhost:3000
```

**Backend API Docs**

```
http://localhost:8000/docs
```

---

## 🔌 API Endpoints

### Ingest text

```
POST /ingest
{
  "text": "I love this platform"
}
```

### Sentiment summary

```
GET /summary
```

### Recent messages

```
GET /recent
```

---

## 📊 How It Works

1. Worker and ingester generate text
2. Backend analyzes sentiment
3. Data stored in database
4. Aggregator computes metrics
5. Frontend polls API
6. Dashboard updates live

---

## 🧪 Example Flow

```
Worker → POST /ingest → Backend
Backend → DB save
Frontend → GET /summary
Frontend → Charts update
```

---

## 🛠 Development

Run backend only:

```
docker-compose up backend
```

Run frontend only:

```
docker-compose up frontend
```

---

## 📈 Future Improvements

* WebSocket realtime updates
* PostgreSQL database
* Kafka streaming
* ML sentiment model
* Authentication
* Multi-tenant dashboards
* Cloud deployment

---

## 👨‍💻 Author

Sadanand Kumar
B.Tech | Machine Learning Engineer Track

---

## 📄 License

MIT


# sentiment-analysis-4
