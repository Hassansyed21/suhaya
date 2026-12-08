# Suhaya deployment foundation

## Architecture

- **Web:** React/Vite static build on Cloudflare Pages.
- **API:** FastAPI container on a managed container host.
- **Database:** managed PostgreSQL with backups and point-in-time recovery.
- **Medical files:** private S3-compatible storage (AWS S3 or Cloudflare R2), never a public Pages asset.
- **Identity:** verified phone/OIDC provider configured server-side.
- **Edge:** Cloudflare DNS/CDN/WAF for public web delivery and API protection.

Do not put patient records, access tokens, database credentials, or storage credentials in the frontend bundle.

## Local development with Docker Compose

1. Install Docker Desktop.
2. Copy `backend/.env.example` to `backend/.env` only if you need local environment overrides. Do not commit it.
3. Set a local-only `POSTGRES_PASSWORD` in your shell environment.
4. From the repository root run:

```powershell
docker compose up --build
```

5. Check `http://localhost:8000/health` and `http://localhost:8000/docs`.
6. The API container runs Alembic migrations before starting FastAPI.

Patient routes remain unavailable until the identity provider values are configured. That is intentional.

## Cloudflare Pages

Create a Cloudflare Pages project for the Suhaya web client, then configure these GitHub repository settings:

### Actions secrets
- `CLOUDFLARE_API_TOKEN` — token with Cloudflare Pages edit/deploy permission for the target account.
- `CLOUDFLARE_ACCOUNT_ID` — the target Cloudflare account ID.

### Actions variables
- `CLOUDFLARE_PAGES_PROJECT` — exact Pages project name.
- `VITE_API_BASE_URL` — public HTTPS API origin, for example `https://api.example.com`.

The workflow `.github/workflows/deploy-web-cloudflare.yml` builds `apps/web` and deploys `apps/web/dist`. It runs on pushes to main that change the web client, or manually via GitHub Actions.

Attach a domain in Cloudflare Pages after the first successful deployment. No domain, Cloudflare account credentials, or project has been configured by this repository change.

## API hosting

Build the API image from the repository root:

```bash
docker build -f backend/Dockerfile -t suhaya-api .
```

Deploy to a managed container host that supports private environment variables, persistent managed PostgreSQL connectivity, health checks and private networking. Set the variables from `backend/.env.example`. Use a managed secret store; do not commit production `.env` files.

Required production setup:
- `DATABASE_URL` for managed PostgreSQL.
- `AUTH_ISSUER`, `AUTH_AUDIENCE`, `AUTH_JWKS_URL` for a verified identity provider.
- `CORS_ORIGINS` set to exact deployed web origins.
- `S3_ENDPOINT_URL`, `S3_REGION`, `S3_BUCKET`, `S3_ACCESS_KEY_ID`, `S3_SECRET_ACCESS_KEY` for a private bucket.
- Rate limiting, WAF rules, backups, alerting, audit retention, malware scanning and incident response.

## Production launch is blocked until

- A real phone verification provider is configured and independently tested.
- PostgreSQL migrations and restore procedures pass in staging.
- Private storage upload, quarantine, malware scanning and deletion are verified.
- Provider-side account deletion is integrated.
- Clinical content and each translation are reviewed and approved.
- Privacy/legal review for Indian data-protection and child-data requirements is complete.
- Security testing, accessibility testing, Android/iOS device testing and a controlled pilot are complete.
