# SambaLink — Technical Architecture

## Product vision
SambaLink connects Brazilian and European communities through music, cultural discovery, events, creators, and community initiatives.

## Initial MVP
1. Public landing page and project information.
2. User registration and profiles (planned; authentication provider not selected).
3. Cultural events and community listings.
4. Multilingual interface: Portuguese, Italian, and English first.
5. SambaLink AI assistant through a server-side OpenAI API integration.

## High-level architecture
- Client: responsive web app first; mobile apps can follow.
- Backend: Python + FastAPI REST API.
- AI service: OpenAI API called only by the backend.
- Database: PostgreSQL in production; SQLite may be used for local development.
- Hosting: choose a provider after testing free-tier limits and data-region requirements.

## Security principles
- Never commit API keys, passwords, tokens, or private credentials.
- Keep secrets in deployment environment variables.
- Validate inputs, rate-limit public endpoints, and avoid logging personal data.
- Add authentication and role-based authorization before user-specific data is introduced.
- Provide privacy notices and data deletion/export processes before public launch.

## Token status
Any SBL token, supply, allocation, sale, or utility discussed so far is a proposal only. No token is deployed or offered by this repository. Obtain specialist legal review, including EU MiCA analysis, before any public token activity.

## Delivery stages
1. Repository foundation and API health check.
2. AI endpoint with server-side key handling.
3. Events and community data model.
4. Authentication, moderation, and privacy controls.
5. Web/mobile interface and deployment.
6. Security, legal, accessibility, and operational review.
