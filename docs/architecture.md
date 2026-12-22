# System Architecture

FLAT SYNC is structured into three primary application services plus a relational database:

- **Frontend (`frontend/`)**: React UI communicating with the backend via REST and WebSocket.
- **Backend (`backend/`)**: Spring Boot REST API, JWT security, WebSocket chat, email/phone verification, and orchestration client (`MatchingServiceClient`) for ML matching.
- **ML Service (`ml-service/`)**: FastAPI microservice serving individual, group, and property compatibility scoring using `models/random_forest.joblib`.
- **Database (`database/`)**: PostgreSQL persistence layer.
