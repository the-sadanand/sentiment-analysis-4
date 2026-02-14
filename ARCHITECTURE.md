# Sentiment Monitoring Platform Architecture

## Overview

The Sentiment Monitoring Platform is a microservices-based system for real-time sentiment analytics. It consists of ingestion services, a processing backend, storage, and a visualization frontend.

---

## High-Level Architecture

```
           +-----------+
           |  Worker   |
           +-----------+
                 |
                 v
           +-----------+
           |  Backend  |
           |  FastAPI  |
           +-----------+
                 |
                 v
           +-----------+
           | Database  |
           | SQLite    |
           +-----------+
                 |
     +-----------+-----------+
     |                       |
     v                       v
+-----------+        +---------------+
| Frontend  |        |  Ingester     |
| React     |        | Data Seeder   |
+-----------+        +---------------+
```

---

## Components

### Backend Service

Responsibilities:

* Accept text ingestion
* Perform sentiment analysis
* Store results
* Aggregate metrics
* Provide API

Modules:

* API routes
* Sentiment analyzer
* Aggregator
* Alerting
* Database ORM

---

### Worker Service

Responsibilities:

* Generate sample text
* Simulate streaming data
* Send to backend API

---

### Ingester Service

Responsibilities:

* Seed initial dataset
* Batch ingestion

---

### Database

SQLite relational storage.

Table:

```
sentiments
- id
- text
- sentiment
```

---

### Frontend

React dashboard:

* Timeline chart
* Distribution pie
* Live feed
* Auto refresh polling

---

## Data Flow

```
Text Source
   ↓
Worker/Ingester
   ↓ POST /ingest
Backend API
   ↓
Sentiment Analyzer
   ↓
Database
   ↓
Aggregator
   ↓ GET /summary
Frontend Dashboard
```

---

## Deployment Architecture

Docker Compose network:

```
frontend → backend:8000
worker → backend:8000
ingester → backend:8000
```

All services communicate via internal Docker DNS.

---

## Scaling Strategy

Future production architecture:

```
           Load Balancer
                |
        +-------+-------+
        |               |
    Backend 1       Backend 2
        |               |
        +-------+-------+
                |
             Database
                |
            Kafka Queue
                |
             Workers
```

---

## Technology Decisions

FastAPI:

* High performance
* Async support
* Auto docs

React + Vite:

* Fast dev server
* Lightweight bundle

Docker:

* Environment parity
* Easy deployment

SQLite:

* Simple MVP storage

---

## Future Architecture Evolution

* PostgreSQL cluster
* Redis cache
* Kafka ingestion
* WebSocket streaming
* ML inference service
* Auth service

---

## Key Design Principles

* Microservices separation
* Stateless services
* API-first design
* Containerized deployment
* Observable pipeline
