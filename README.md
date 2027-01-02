# TraceChain

Farm-to-shop traceability for agriculture. The demo product is Pakistani mangoes.

A farm records a harvest, a packhouse packs it into a batch with a QR code, an inspector checks it, and every company records each movement. Anyone can scan the code to see where the fruit came from. If something is wrong, the batch is recalled and every holder is alerted.

Semester project for Web Technologies (Project 07).

**Status:** project skeleton. Features are being built.
**Live site:** coming soon

## Parts

| Folder | What it is | Runs on |
|---|---|---|
| `frontend` | Website and dashboards: Next.js, TypeScript, Tailwind CSS | Vercel |
| `backend` | API: Express, TypeScript, Prisma, PostgreSQL, Redis, Socket.IO | AWS EC2 with Docker; database on Neon |
| `ai-layer` | Optional service for unusual temperatures: Python, FastAPI | Same AWS server |
| `deploy` | Files and guide for the live server | |
| `e2e` | Browser tests: Playwright | |
| `docs` | Project context, design, security, SEO, report | |

## Run it on your laptop

You need Node.js 24, Git and Docker Desktop. The commands are for PowerShell; in Git Bash, use `cp` instead of `copy`.

```powershell
git clone https://github.com/SabihaMetlo/TraceChain.git
cd TraceChain
docker compose up -d
```

Backend, in the first terminal:

```powershell
cd backend
npm install
copy .env.example .env
npx prisma generate
npm run dev
```

Frontend, in a second terminal:

```powershell
cd frontend
npm install
copy .env.example .env.local
npm run dev
```

Open <http://localhost:3000>. To check the API, open <http://localhost:3000/api/health>.

AI service (optional), with Python 3.12:

```powershell
cd ai-layer
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python -m uvicorn app.main:app --port 8000
```

## Checks

| Folder | Commands |
|---|---|
| `frontend` | `npm run lint`, `npm run build` |
| `backend` | `npm run lint`, `npm run build`, `npm test` |
| `ai-layer` | `.venv\Scripts\python -m pytest` |

GitHub Actions runs the same checks on every pull request.

## Deployment

See [deploy/README.md](deploy/README.md). After a merge to `main`, Vercel updates the frontend, and GitHub Actions updates the backend once all checks pass.

## Working together

- Work on a branch such as `feat/21-login`, then open a pull request.
- Nobody pushes straight to `main`.
- Never commit `.env` files, keys or passwords.
- The project rules, API and data shapes are in [docs/HANDOFF.md](docs/HANDOFF.md).
