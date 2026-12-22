# API Documentation

## Backend REST Endpoints (`/api`)

- `/api/auth` — Authentication, registration, and OTP verification
- `/api/users` — User profile management
- `/api/preferences` — Lifestyle and housing preferences
- `/api/properties` — Property management
- `/api/listings` — Shared accommodation listings
- `/api/matches` — Individual and group roommate matches
- `/api/groups` & `/api/group-members` — Co-renter groups, invitations, and property voting
- `/api/contact-requests` — Connection requests between users
- `/api/chat` & `/ws` — Messaging and real-time WebSocket chat
- `/api/notifications` — User notifications
- `/api/admin` — Administrative operations

## ML Service Endpoints (`/api/v1`)

- `GET /api/v1/health`
- `POST /api/v1/match/individual`
- `POST /api/v1/match/group`
- `POST /api/v1/match/property`
