# TraceChain: shared project context

The team's master copy. Roll 09 keeps it up to date.

Sections are numbered S1 to S20, so anyone can say "see S9" and mean the same thing.

## S1. Project

TraceChain is a farm-to-shop traceability web app for **agriculture**. The demo product is **Pakistani mangoes**.

A farm records a harvest. A packhouse turns harvest lots into a batch and prints a QR code. An inspector passes or fails the batch. Distributors and retailers record each movement. Anyone can scan the QR code to see where the fruit came from. Temperatures are recorded in storage and transport, and suppliers keep their certificates current. If something is wrong, the batch is recalled and every holder is alerted.

It is Project 07 in the instructor's brief, for the Web Technologies course. **The instructor's brief is the final authority.** If this handoff and the brief disagree, follow the brief and tell Roll 09.

**Goal:** a simple, working, deployed and presentable project. We are beginners, so clear code beats clever code.

## S2. Team and ownership

| Member | Responsibility | Owns these paths | Reviews |
|---|---|---|---|
| Roll 09 (Team Leader) | Leadership, GitHub, integration, deployment on Vercel and AWS | `.github/`, `deploy/`, `e2e/`, `docker-compose.yml`, the frontend and backend Dockerfiles, `README.md`, `docs/HANDOFF.md`, `docs/report.md`, `docs/demo-script.md` | All pull requests |
| Roll 16 | UI/UX design, AI and security | `frontend/components/ui/`, `frontend/app/globals.css`, `frontend/lib/utils.ts` (new), `ai-layer/`, `docs/design.md`, `docs/design/` (new), `docs/security.md` | Roll 76's UI, Roll 21's security |
| Roll 21 | Backend | `backend/` | API-related changes |
| Roll 76 | Frontend development | The rest of `frontend/`, `docs/seo.md` | UI integration |

Each member's own handoff lists the exact files, phase by phase. Do not edit another member's files without asking them first.

## S3. Scope

**Mandatory for every project in the brief**

- Registration, login, email verification, password reset
- RBAC, permissions and protected routes
- Multi-tenancy: many companies with isolated data
- Separate dashboards for each role
- Approval workflows and state management
- Normalised relational database with constraints
- Email, in-app and real-time notifications
- KPIs, charts and exportable reports
- Rate limiting, validation and secure sessions
- Activity logs and sensitive-action history
- Unit, integration and E2E tests
- Docker, environment configuration and CI/CD
- Live deployment and basic SEO

**TraceChain's nine core modules**

1. Raw material and origin management
2. Batch and product registration with unique codes
3. Supply chain tracking
4. Product journey verification by code or QR
5. Quality inspection management, including certification records
6. Product recall management
7. Cold-chain monitoring integration
8. Supplier compliance management
9. Reports and analytics: traceability, product history, quality, performance

**Public website:** company profile, services and solutions, supplier network, origin verification and public product journey. No registration is needed to verify a product.

**Optional, for grace marks:** a Python AI service for unusual temperatures and a recall impact summary. Start it only after the mandatory features are deployed.

**Not in version 1:** per-box serials, pallets, GS1, blockchain or hash chains, physical sensor hardware (a simulator stands in), payments, orders, chat, a mobile app, and uploads other than certificates.

## S4. Roles and visibility

Each account belongs to one organisation, and in version 1 each organisation has one account. The server sets the role from the organisation type. The platform admin is the exception: it has no organisation.

| Role (code) | Name in the brief | Can do | Can see |
|---|---|---|---|
| `PLATFORM_ADMIN` | Platform Admin | Approve organisations, manage users and permissions | Organisations, users, all audit logs |
| `FARMER` | Supplier | Upload certificates, create and send harvest lots | Own lots and the status of their batches |
| `PACKHOUSE` | Manufacturer | Manage products and requirements, verify certificates, receive lots, create batches, ship, decide recalls | Own batches and their full journey |
| `INSPECTOR` | Quality Inspector | Inspect batches, record certifications, propose recalls | Batches assigned to them |
| `DISTRIBUTOR` | Distributor | Receive shipments, ship to retailers, acknowledge recalls | Own stock and shipments |
| `RETAILER` | Retailer | Receive shipments, record sales, acknowledge recalls | Own stock and shipments |
| Public visitor | Visitor | Scan or type a batch code | Public summary only |

**Public pages** show variety, farm name and city, packhouse, harvest and packing dates, inspection result, the journey by city and date, and recall status. They never show emails, quantities or internal notes.

## S5. Main journey and business rules

1. An organisation registers, verifies its email and waits for admin approval.
2. The packhouse adds products and compliance requirements. The farmer uploads certificates and the packhouse verifies them.
3. The farmer creates a harvest lot and chooses a packhouse (`SENT`).
4. The packhouse receives the lot (`RECEIVED`).
5. The packhouse creates a batch from one or more lots and chooses an inspector (`AWAITING_QA`). The packhouse's stock becomes the batch's total boxes.
6. The inspector records `PASS` (batch becomes `RELEASED`) or `FAIL` (batch becomes `REJECTED`).
7. The packhouse ships boxes to a distributor, who receives them.
8. The distributor ships boxes to a retailer, who receives them and records sales.
9. A buyer scans the QR code and sees the journey.
10. If needed, the inspector proposes a recall and the packhouse approves or rejects it.

**Rules the server must enforce**

- An unapproved organisation can only see the "Waiting for approval" screen.
- Every batch belongs to a product. A lot can belong to only one batch.
- A farmer can send a lot only with a verified, unexpired certificate for each mandatory requirement of that packhouse.
- Only `RELEASED` batches can be shipped or sold.
- Nobody can ship or sell more boxes than they hold. Use a database transaction.
- Shipping removes boxes from the sender. Receiving adds them to the receiver.
- A recalled batch cannot be shipped or sold. Boxes already in transit can still be received.
- Only one proposed or active recall per batch.
- Approving a recall notifies every other organisation that holds the batch or has it in transit.
- A temperature outside the product's range alerts the packhouse and the current holder. The inspector decides whether to propose a recall.
- The demo mango range is 10 to 13 °C. Check it against a post-harvest source before the report.

## S6. Statuses

| Item | Statuses |
|---|---|
| Organisation | `PENDING` → `APPROVED` or `REJECTED` |
| Certificate | `PENDING` → `VERIFIED` or `REJECTED`; expiry is worked out from its date |
| Harvest lot | `SENT` → `RECEIVED` |
| Batch | `AWAITING_QA` → `RELEASED` or `REJECTED`; `RELEASED` → `RECALLED` (final) |
| Shipment | `DISPATCHED` → `RECEIVED` |
| Recall | `PROPOSED` → `ACTIVE` → `CLOSED`, or `PROPOSED` → `REJECTED` |

## S7. Tech stack

The brief recommends this stack. NestJS is its advanced option; we use Express.

| Layer | Choice |
|---|---|
| Frontend | Next.js 16, React 19, TypeScript 5.9, Tailwind CSS 4, shadcn/ui, Recharts 3 |
| Backend | Node.js 24, Express 5, TypeScript 5.9, Zod 4, Socket.IO 4 |
| Database | PostgreSQL 17, **Prisma 6** (not 7) |
| Cache | Redis: rate limits and cached public pages |
| Auth | JWT in httpOnly cookies, argon2 |
| Files and email | Cloudinary; Brevo HTTP API |
| Design | Minimalist brutalist "crate label" theme; Public Sans and Big Shoulders Stencil fonts; Lucide icons |
| QR and exports | `qrcode`, ExcelJS, PDFKit, CSV |
| AI (optional) | Python 3.12, FastAPI, scikit-learn |
| Testing | Vitest 3, Supertest, Playwright, pytest |
| DevOps | Docker, GitHub Actions, GitHub Container Registry |
| Frontend hosting | Vercel |
| Backend hosting | One AWS EC2 server in Singapore, running Docker: Caddy (HTTPS), the API, Redis, and later the AI service |
| Database hosting | Neon, Singapore |

The npm packages are already installed, except shadcn/ui, which Roll 16 adds. Do not upgrade a major version without asking Roll 09.

**Hosting is decided.** Roll 09 runs the AWS and Vercel accounts, and nobody else needs a login for them. On your own laptop nothing changes: Docker still gives you PostgreSQL and Redis.

## S8. Repository and current status

Repository: <https://github.com/SabihaMetlo/TraceChain>

```text
tracechain/
├─ frontend/                Next.js (Roll 76)
│  ├─ app/(public)/         public pages
│  ├─ app/(auth)/           login, register, reset
│  ├─ app/app/              dashboards and pages after login
│  ├─ components/           shared feature components
│  ├─ components/ui/        design system (Roll 16)
│  └─ lib/                  API client, types, mock data, socket, session
├─ backend/                 Express API (Roll 21)
│  ├─ prisma/               schema, migrations, seed
│  ├─ src/routes/           one file per resource
│  ├─ src/services/         business rules
│  ├─ src/schemas/          Zod input schemas
│  ├─ src/middleware/       auth, roles, validation, errors, rate limits
│  ├─ src/lib/              prisma, redis, email, upload, tokens, ai-client
│  ├─ src/sockets/          Socket.IO
│  └─ tests/
├─ ai-layer/                Python AI service (Roll 16)
├─ docs/                    handoff, design, security, SEO, report, demo script
├─ e2e/                     Playwright (Roll 09)
├─ deploy/                  AWS server files and guide (Roll 09)
├─ .github/workflows/       ci.yml, deploy.yml (Roll 09)
└─ docker-compose.yml       PostgreSQL and Redis for local work
```

`frontend`, `backend` and `e2e` each have their own `package.json`. There is **no** root `package.json`, so run npm commands inside the right folder.

**Status on 2 January 2027**

- The skeleton is on `main`, and all three CI jobs (`frontend`, `backend`, `ai-layer`) pass.
- These work: `GET /api/health`, the placeholder pages and the basic AI service.
- Everything else is a placeholder marked `TODO (Roll ..)`. No features are built yet.
- The design theme is chosen. The prototype in Google Stitch is not drawn yet.
- Nothing is deployed yet. The AWS files are ready in `deploy/`. Until the server is connected, the "Deploy" run on GitHub is skipped (grey).
- CI already has a test database and Redis for the `backend` job.

## S9. API contract

Frontend and backend must follow this exactly. Any change needs a **CONTRACT CHANGE** note to Roll 09, who updates all four handoffs.

**Response format**

```json
{ "data": {} }
```

```json
{ "error": { "code": "VALIDATION_ERROR", "message": "Readable message", "fields": { "email": "Enter a valid email" } } }
```

| Status | `code` | Meaning |
|---|---|---|
| 400 | `VALIDATION_ERROR` | Invalid input; `fields` says which |
| 401 | `UNAUTHENTICATED` | Not logged in, or wrong email or password |
| 403 | `FORBIDDEN` | Logged in but not allowed |
| 403 | `EMAIL_NOT_VERIFIED` | Login blocked until the email is verified |
| 403 | `ORG_NOT_APPROVED` | Organisation is still waiting for approval |
| 404 | `NOT_FOUND` | Does not exist, or belongs to someone else |
| 409 | `CONFLICT` | Wrong state, for example shipping a recalled batch |
| 429 | `RATE_LIMITED` | Too many attempts, including a locked account |

- Field names are camelCase. Dates are ISO 8601: `2027-01-15` for a day, `2027-01-15T09:30:00.000Z` for a moment.
- Lists come newest first, at most 100 items. Temperature readings are the exception: oldest first.
- `POST` and `PATCH` return the created or updated item in the same shape as its `GET`.
- Every API response sends the header `Cache-Control: no-store`. Vercel can keep copies of responses, and one company must never receive another company's copy. Caching of public pages happens in Redis only.

**Accounts**

| Method and path | Who | Body or purpose |
|---|---|---|
| `POST /api/auth/register` | Public | orgName, orgType, city, name, email, password |
| `POST /api/auth/verify-email` | Public | token |
| `POST /api/auth/login` | Public | email, password → `Me`, and sets cookies |
| `POST /api/auth/refresh` | Session | Renew the session |
| `POST /api/auth/logout` | Session | End the session |
| `GET /api/auth/me` | Logged in | `Me` |
| `GET /api/auth/socket-token` | Logged in | `{ token }` |
| `POST /api/auth/forgot-password` | Public | email |
| `POST /api/auth/reset-password` | Public | token, password |

**Admin**

| Method and path | Who | Body or purpose |
|---|---|---|
| `GET /api/admin/orgs?status=` | Admin | `AdminOrg[]` |
| `PATCH /api/admin/orgs/:id` | Admin | status |
| `GET /api/admin/users` | Admin | `AdminUser[]` |
| `PATCH /api/admin/users/:id` | Admin | isActive |
| `GET /api/admin/permissions` | Admin | `PermissionMatrix` |
| `PUT /api/admin/permissions` | Admin | role, permissions |

**Origin and compliance**

| Method and path | Who | Body or purpose |
|---|---|---|
| `GET /api/orgs?type=` | Logged in | Approved organisations, `OrgRef[]` |
| `GET /api/products` | Related roles | `Product[]` |
| `POST /api/products` | Packhouse | name, variety, packSize, minTempC, maxTempC |
| `GET /api/requirements?packhouseOrgId=` | Packhouse, Farmer | `Requirement[]`; a packhouse always gets its own |
| `POST /api/requirements` | Packhouse | name, description, mandatory |
| `GET /api/certificates` | Related roles | `Certificate[]` |
| `POST /api/certificates` | Farmer, Inspector | multipart: file, type, number, issuedBy, issueDate, expiryDate, and requirementId or batchId |
| `POST /api/certificates/:id/verify` | Packhouse | Accept |
| `POST /api/certificates/:id/reject` | Packhouse | Refuse |
| `GET /api/lots` | Farmer, Packhouse | `Lot[]` |
| `POST /api/lots` | Farmer | packhouseOrgId, variety, harvestDate, quantityKg |
| `POST /api/lots/:id/receive` | Packhouse | Receive a lot |

**Batches and movement**

| Method and path | Who | Body or purpose |
|---|---|---|
| `GET /api/batches` | Related roles | `Batch[]` |
| `GET /api/batches/:id` | Related roles | `BatchDetail` |
| `POST /api/batches` | Packhouse | productId, lotIds, inspectorOrgId, variety, packedDate, bestBeforeDate, totalBoxes |
| `GET /api/batches/:id/qr` | Packhouse | PNG linking to `/verify/{publicCode}` |
| `POST /api/batches/:id/inspection` | Inspector | result, notes |
| `GET /api/stock` | Packhouse, Distributor, Retailer | `StockItem[]` |
| `GET /api/shipments?direction=in\|out` | Packhouse, Distributor, Retailer | `Shipment[]` |
| `POST /api/shipments` | Packhouse, Distributor | batchId, toOrgId, boxes |
| `POST /api/shipments/:id/receive` | Receiver | Receive a shipment |
| `POST /api/sales` | Retailer | batchId, boxes → updated `StockItem` |

**Cold chain and recalls**

| Method and path | Who | Body or purpose |
|---|---|---|
| `POST /api/sensors/readings` | Sensor, `X-Device-Key` | batchCode, temperatureC, recordedAt |
| `GET /api/batches/:id/temperatures` | Related roles | `TemperatureReading[]` |
| `GET /api/batches/:id/ai/anomalies` | Related roles | Optional AI: `AiAnomalies` |
| `GET /api/recalls` | Related roles | `Recall[]` |
| `POST /api/recalls` | Inspector | batchId, reason |
| `POST /api/recalls/:id/approve` | Packhouse | Approve |
| `POST /api/recalls/:id/reject` | Packhouse | Reject |
| `POST /api/recalls/:id/close` | Packhouse | Close |
| `POST /api/recalls/:id/acknowledge` | Holder | Confirm the stock is set aside |
| `GET /api/recalls/:id/ai/summary` | Related roles | Optional AI: `AiSummary` |

**Dashboards, reports, alerts and public**

| Method and path | Who | Body or purpose |
|---|---|---|
| `GET /api/dashboard` | Logged in | `Dashboard` for the user's role |
| `GET /api/reports/:type?format=csv\|xlsx\|pdf` | Related roles | type: traceability, quality, compliance, performance, batches, shipments, recalls |
| `GET /api/notifications` | Logged in | `Notification[]` |
| `PATCH /api/notifications/:id/read` | Owner | Mark as read |
| `GET /api/audit-logs` | Logged in | `AuditLog[]`; admin sees all, others see their own organisation |
| `GET /api/public/batches/:publicCode` | Public | `PublicBatch` |
| `GET /api/public/recalls` | Public | `PublicRecall[]` |
| `GET /api/public/network` | Public | `NetworkOrg[]` |
| `GET /api/health` | Public | `{ status: "ok" }` |

## S10. Data shapes

Roll 76 puts these in `frontend/lib/types.ts` and builds the mock data from them. Roll 21 returns exactly these fields inside `data`.

```ts
type Role = "PLATFORM_ADMIN" | "FARMER" | "PACKHOUSE" | "INSPECTOR" | "DISTRIBUTOR" | "RETAILER";
type OrgType = Exclude<Role, "PLATFORM_ADMIN">;
type OrgStatus = "PENDING" | "APPROVED" | "REJECTED";
type CertificateStatus = "PENDING" | "VERIFIED" | "REJECTED";
type LotStatus = "SENT" | "RECEIVED";
type BatchStatus = "AWAITING_QA" | "RELEASED" | "REJECTED" | "RECALLED";
type ShipmentStatus = "DISPATCHED" | "RECEIVED";
type RecallStatus = "PROPOSED" | "ACTIVE" | "CLOSED" | "REJECTED";
type EventType = "PACKED" | "INSPECTED" | "SHIPPED" | "RECEIVED" | "SOLD" | "RECALLED";

type OrgRef = { id: string; name: string; city: string };
type BatchRef = { id: string; publicCode: string; productName: string; status: BatchStatus };

type Me = {
  user: { id: string; name: string; email: string; role: Role };
  org: { id: string; name: string; type: OrgType; status: OrgStatus } | null; // null for admin
};

type AdminOrg = OrgRef & { type: OrgType; status: OrgStatus; email: string; createdAt: string };
type AdminUser = {
  id: string; name: string; email: string; role: Role; orgName: string | null;
  isActive: boolean; createdAt: string;
};
type PermissionMatrix = { all: string[]; roles: { role: OrgType; permissions: string[] }[] };

type Product = {
  id: string; productCode: string; name: string; variety: string;
  packSize: string; minTempC: number; maxTempC: number; // packSize example: "5 kg box"
};
type Requirement = {
  id: string; packhouse: OrgRef; name: string; description: string; mandatory: boolean;
};
type Certificate = {
  id: string; org: OrgRef; requirementId: string | null; batchId: string | null;
  type: string; number: string; issuedBy: string; issueDate: string; expiryDate: string;
  fileUrl: string; status: CertificateStatus; expired: boolean;
};
type Lot = {
  id: string; lotCode: string; farm: OrgRef; packhouse: OrgRef; batch: BatchRef | null;
  variety: string; harvestDate: string; quantityKg: number; status: LotStatus; createdAt: string;
};

type Batch = BatchRef & {
  variety: string; packhouse: OrgRef; inspector: OrgRef; packedDate: string;
  bestBeforeDate: string; totalBoxes: number; createdAt: string;
};
type TraceEvent = { id: string; type: EventType; org: OrgRef; note: string | null; createdAt: string };
type BatchDetail = Batch & {
  product: Product; lots: Lot[]; certificates: Certificate[]; events: TraceEvent[];
  inspection: { result: "PASS" | "FAIL"; notes: string; createdAt: string } | null;
};

type StockItem = { id: string; batch: BatchRef; boxes: number };
type Shipment = {
  id: string; batch: BatchRef; from: OrgRef; to: OrgRef; boxes: number;
  status: ShipmentStatus; dispatchedAt: string; receivedAt: string | null;
};
type TemperatureReading = {
  id: string; temperatureC: number; recordedAt: string; source: string; outOfRange: boolean;
};
type Recall = {
  id: string; batch: BatchRef; reason: string; status: RecallStatus;
  createdAt: string; decidedAt: string | null;
  holders: { org: OrgRef; boxesHeld: number; acknowledgedAt: string | null }[];
};

type Dashboard = {
  cards: { label: string; value: number }[];
  charts: { title: string; type: "bar" | "line" | "pie"; points: { label: string; value: number }[] }[];
};
type Notification = {
  id: string; title: string; body: string; link: string; readAt: string | null; createdAt: string;
};
type AuditLog = {
  id: string; userName: string; orgName: string | null; action: string;
  entity: string; entityId: string; createdAt: string;
};

type PublicBatch = {
  publicCode: string; productName: string; variety: string; status: BatchStatus;
  farms: { name: string; city: string; harvestDate: string }[];
  packhouse: { name: string; city: string }; packedDate: string; bestBeforeDate: string;
  inspection: { result: "PASS" | "FAIL"; date: string } | null;
  journey: { type: EventType; city: string; date: string }[];
  recall: { reason: string; date: string } | null;
};
type PublicRecall = {
  publicCode: string; productName: string; variety: string; packhouseName: string;
  reason: string; date: string;
};
type NetworkOrg = { name: string; type: OrgType; city: string };

type AiAnomalies = { available: boolean; outOfRange: number[]; unusual: number[] }; // positions in the readings list
type AiSummary = { available: boolean; summary: string | null };
```

## S11. Permissions

The admin can switch these on or off for each role. The server checks the permission **and** organisation ownership. Admin pages check the admin role itself, so the admin cannot lock themselves out.

| Permission | On by default for |
|---|---|
| `lot.create` | Farmer |
| `lot.receive` | Packhouse |
| `product.manage` | Packhouse |
| `requirement.manage` | Packhouse |
| `certificate.upload` | Farmer, Inspector |
| `certificate.verify` | Packhouse |
| `batch.create` | Packhouse |
| `batch.inspect` | Inspector |
| `shipment.create` | Packhouse, Distributor |
| `shipment.receive` | Distributor, Retailer |
| `sale.create` | Retailer |
| `recall.propose` | Inspector |
| `recall.decide` | Packhouse |
| `recall.acknowledge` | Distributor, Retailer |
| `report.view` | Everyone except the admin |

## S12. Notifications and real-time

- The browser gets a short-lived token from `/api/auth/socket-token`, then connects to Socket.IO at `NEXT_PUBLIC_SOCKET_URL`. On the live site this is the HTTPS address of the AWS server, not the Vercel address.
- The server checks the token and joins the socket to the room `org:{orgId}`.
- The event `notification:new` sends `{ id, title, body, link, createdAt }`.
- One backend function, `notify()`, saves the notification, emits the event and sends the email. A failed email must not fail the main action.
- Send a notification for: organisation decision, lot sent, inspection needed, inspection result, shipment dispatched, recall proposed, recall approved or rejected, certificate submitted or decided, temperature out of range.

## S13. Security rules

- Passwords: at least 10 characters, argon2 hash, never logged.
- Access token 15 minutes. Refresh token 7 days, stored hashed and rotated.
- Cookies: httpOnly, Secure in production, SameSite=Lax.
- Next.js rewrites `/api/*` to Express, so cookies stay first-party.
- Verification links expire in 24 hours and reset links in 30 minutes. Both work once.
- Lock an account for 15 minutes after 5 failed logins.
- "Forgot password" gives the same answer whether or not the email exists.
- Registration can never create a `PLATFORM_ADMIN`. The seed script creates it.
- Check role or permission **and** organisation ownership on the server for every protected request.
- Validate all input with Zod. Check the Origin header on requests that change data.
- Rate-limit login, reset and public endpoints. Use helmet and a CORS allow-list.
- In CSV and Excel exports, neutralise text that starts with `=`, `+`, `-` or `@`.
- The sensor endpoint needs a device key and rejects impossible values.
- The AI service needs a service key. Browsers never call it.
- Certificate uploads: PDF, JPG or PNG, at most 2 MB, visible only to related organisations.
- On the AWS server, only ports 80 and 443 are open to everyone, plus 22 for SSH with a key. The API port, Redis and the AI service are never open to the internet.
- Live secrets exist only in the `.env` file on the server and in the Vercel settings.
- **The repository is public.** Never commit `.env` files, and never paste secrets or real personal data into AI tools.

## S14. Pages

- **Public:** `/`, `/about`, `/services`, `/network`, `/how-it-works`, `/verify`, `/verify/[code]`, `/recalls`
- **Auth:** `/register`, `/login`, `/verify-email`, `/forgot-password`, `/reset-password`
- **App, all roles:** `/app`, `/app/pending`, `/app/notifications`, `/app/audit`
- **App, by role:** `/app/lots`, `/app/products`, `/app/compliance`, `/app/batches`, `/app/batches/[id]`, `/app/stock`, `/app/shipments`, `/app/cold-chain`, `/app/recalls`, `/app/reports`
- **Admin:** `/app/admin/orgs`, `/app/admin/users`, `/app/admin/permissions`

| Dashboard | Shows |
|---|---|
| Admin | Organisations by type, pending approvals |
| Farmer | Lots sent and received, kilograms by month |
| Packhouse | Batches by status, boxes shipped, open recalls |
| Inspector | Waiting inspections, pass and fail counts |
| Distributor | Stock, incoming shipments, recall tasks |
| Retailer | Stock, boxes sold, recall alerts |

## S15. Setup and Git workflow

**First time, on your own laptop** (Node.js 24 LTS, Git and VS Code installed; Docker Desktop for the database)

Keep the project outside OneDrive, for example in `C:\Projects`. These commands are for PowerShell.

```powershell
git clone https://github.com/SabihaMetlo/TraceChain.git
cd TraceChain/frontend
npm install
copy .env.example .env.local
cd ../backend
npm install
copy .env.example .env
npx prisma generate
cd ..
docker compose up -d
```

Run `npm run dev` inside `backend` (port 4000), and in a second terminal inside `frontend` (port 3000). If PowerShell says "running scripts is disabled", use Git Bash instead, where `copy` is `cp`.

**Every task**

```powershell
git switch main
git pull
git switch -c feat/21-login
# work, then test
git add .
git commit -m "feat(auth): add login"
git push -u origin feat/21-login
```

Then open a pull request on GitHub.

- Branch names: `feat/`, `fix/` or `docs/`, then your roll number, then the topic.
- Nobody pushes straight to `main`. Merge needs one review and three green checks.
- Before you push, run `npm run lint` and `npm run build` in the folder you changed, plus `npm test` in `backend`.
- Always commit `package-lock.json` when you add a package. CI fails without it.
- If `package-lock.json` has a merge conflict, take the version from `main`, run `npm install` again and commit the result.

**Environment files** (copy the `.env.example`; never commit the real one)

| File | Variables |
|---|---|
| `backend/.env` | PORT, DATABASE_URL, JWT_ACCESS_SECRET, JWT_REFRESH_SECRET, WEB_URL, BREVO_API_KEY, EMAIL_FROM, REDIS_URL, CLOUDINARY_URL, AI_SERVICE_URL, AI_SERVICE_KEY, SENSOR_API_KEY |
| `frontend/.env.local` | API_URL, NEXT_PUBLIC_SOCKET_URL, NEXT_PUBLIC_SITE_URL, NEXT_PUBLIC_GA_ID |
| `ai-layer/.env` | AI_SERVICE_KEY |

Anything starting with `NEXT_PUBLIC_` is visible in the browser, so never put a secret there. These files are for your laptop. Roll 09 sets the live values, so tell Roll 09 when you add a new variable.

## S16. Phases

A phase is finished only when it works on the merged `main` branch. Dates come after the deadline is confirmed.

| Phase | Roll 09 | Roll 16 | Roll 21 | Roll 76 |
|---|---|---|---|---|
| 0. Setup | GitHub rules, README, AWS server, first deploy | Theme, shadcn/ui, Stitch prototype | Errors, env checks, full schema, seed | Layouts, API client, types, mock data |
| 1. Accounts | Live email settings, CI database | Form components | Auth, permissions, approval, audit | Auth and admin pages |
| 2. Origin | Cloudinary, seed plan | Tables, badges | Products, compliance, lots | Products, compliance, lot pages |
| 3. Trace | Integration check | Crate label, timeline | Batches, QR, inspection, stock, shipments, sales, public API | Batch, stock, shipment, verify pages |
| 4. Monitor | Live deploy check | Security review | Cold chain, recalls, alerts, dashboards, reports | Cold chain, recalls, alerts, charts, reports |
| 5. Finish | E2E tests, SEO tools | Accessibility, fixes | Missing tests, fixes | Public pages, SEO |
| 6. Optional AI | Add the AI container | Python service | Connect it with a fallback | Show results |
| 7. Submit | Report, video, ZIP | Security section | Database section | Screenshots, SEO section |

## S17. Definition of done and submission

**A feature is done when**

- It works for the right role and is refused for the wrong one.
- It handles loading, empty, error and success states.
- It has unit or integration tests. The main journey has an E2E test.
- It is reviewed, merged and working on the live link.
- A screenshot is saved for the report, and its author can explain the code in the viva.

**Submission:** one ZIP named `TraceChain_YourName_RollNo.zip`

- `1_Report/`: report PDF
- `2_Code/`: frontend, backend and AI code, README and `.env.example` files; no `node_modules`, build folders or secrets
- `3_Live_Link.txt`: live URL, GitHub URL and a demo login for **every role**
- `4_Demo_Video/`: the video or its link

## S18. Open decisions

| Open item | Owner |
|---|---|
| Submission deadline | 09 |
| End date of the AWS free plan, which must be after the demo and marking | 09 |
| Course rules on AI-assisted work | 09 |
| Keep the repository public, or make it private and give the instructor access | 09 |
| Confirm mango as the demo product | All |
| Approve the Stitch prototype before Phase 1 pages are styled | All |
| Agree that Roll 16 builds the AI service and Roll 21 connects it | 16, 21 |
| Confirm the additions in S19 | All |

## S19. What changed

**Version 3.2 (2 January 2027): files and design**

- Part 1 of every handoff now lists the exact files to work in, phase by phase.
- New theme: minimalist brutalism with mango, black and white. It replaces the old green and orange colours.
- Roll 16 draws an early prototype in Google Stitch in Phase 0.
- No endpoint or data shape has changed.

**Version 3.1 (2 January 2027): the backend moves to AWS**

- The backend runs on one AWS EC2 server instead of Render. The frontend stays on Vercel and the database on Neon.
- Redis runs on the same server, so an Upstash account is no longer needed.
- New rules: `Cache-Control: no-store` on API responses (S9) and the server rules in S13.
- No endpoint, data shape or page has changed.

**Version 3.0 (1 January 2027)**

- Folders are now `frontend`, `backend` and `ai-layer`. The old `apps/...` paths are gone.
- **Added so four separate AI chats build matching code:** error codes (S9), data shapes (S10) and permission names (S11).
- **Small gaps filled.** Object to any of these before Phase 1:
  - The platform admin has no organisation, so `org` is `null`.
  - A farmer reads requirements with `?packhouseOrgId=`.
  - A certificate that an inspector adds to a batch is saved as `VERIFIED`, because the inspector is the authority for it.
  - The recall reason is public, so the recall form must say so.
  - An out-of-range alert is sent when readings **go** out of range, not for every bad reading.

## S20. Session handoff note

```text
HANDOFF NOTE
Date and roll number:
Branch:
Finished:
Files changed:
Tested how, and result:
Not working or unfinished:
Contract changes (or "none"):
Needed from teammates:
Next task:
```
