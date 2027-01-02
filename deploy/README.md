# Deployment guide

The frontend runs on Vercel. The backend runs on one AWS EC2 server with Docker. The database is on Neon.

| File here | What it does |
|---|---|
| `docker-compose.prod.yml` | Starts Caddy (HTTPS), the backend and Redis on the server |
| `Caddyfile` | Sends HTTPS traffic to the backend |
| `.env.example` | List of the live settings |
| `setup-server.sh` | Prepares a new server; run it once |
| `deploy.sh` | Starts a new version; GitHub Actions runs it |

Do the steps in this order. Never share or screenshot a password, a key or the `.env` file.

## 1. Make the AWS account safe

1. Turn on MFA for the root user, and create an IAM user for daily work.
2. Under **Billing and Cost Management**, note the end date of the free plan and the credits left, and create a budget alert.
3. Do not turn on AWS Organizations, because that changes the account to the paid plan.

## 2. Start the server

1. In the AWS console, choose the region **Asia Pacific (Singapore)** at the top right.
2. Open **EC2 → Launch instance** and choose:
   - Name: `tracechain-api`
   - Image: **Ubuntu Server LTS, 64-bit (x86)**
   - Type: **t3.micro** (not t4g, which cannot run our image)
   - Key pair: create one and keep the `.pem` file safe, outside the project folder
   - Network: allow **SSH**, **HTTPS** and **HTTP** traffic from anywhere
   - Storage: **20 GiB gp3**
3. Open **Elastic IPs → Allocate**, then **Associate** the address with the server. This address never changes.

## 3. Give the server a name

HTTPS needs a name. Create a free subdomain, for example at <https://www.duckdns.org>, and set it to the Elastic IP.

This guide calls it `YOUR-API-ADDRESS`, for example `tracechain-api.duckdns.org`.

## 4. Prepare the server

Select the server in the EC2 console and choose **Connect → EC2 Instance Connect**. A terminal opens in the browser.

```bash
curl -fsSLO https://raw.githubusercontent.com/SabihaMetlo/TraceChain/main/deploy/setup-server.sh
bash setup-server.sh
```

Close the terminal, connect again, and create the settings file:

```bash
cd ~/tracechain
curl -fsSL https://raw.githubusercontent.com/SabihaMetlo/TraceChain/main/deploy/.env.example -o .env
chmod 600 .env
nano .env
```

Fill in `API_DOMAIN` now. Add `DATABASE_URL` and the three keys when Roll 21 starts using the database, and `WEB_URL` in step 7. In nano, save with Ctrl+O and Enter, and close with Ctrl+X.

## 5. Let GitHub reach the server

Still on the server, make a key that is used only for deployment:

```bash
ssh-keygen -t ed25519 -N "" -C github-deploy -f ~/deploy_key
cat ~/deploy_key.pub >> ~/.ssh/authorized_keys
cat ~/deploy_key
cut -d' ' -f1,2 /etc/ssh/ssh_host_ed25519_key.pub
```

On GitHub, open **Settings → Secrets and variables → Actions**.

| Tab | Name | Value |
|---|---|---|
| Secrets | `EC2_HOST` | The Elastic IP |
| Secrets | `EC2_USER` | `ubuntu` |
| Secrets | `EC2_SSH_KEY` | Everything `cat ~/deploy_key` printed, with the BEGIN and END lines |
| Secrets | `EC2_HOST_KEY` | The last line, which starts with `ssh-ed25519` |
| Variables | `API_DOMAIN` | `YOUR-API-ADDRESS`, without `https://` |

Then delete the key from the server: `rm ~/deploy_key ~/deploy_key.pub`

## 6. Deploy the backend

On GitHub, open **Actions → Deploy → Run workflow**. When it is green, open `https://YOUR-API-ADDRESS/api/health`. You should see `{"data":{"status":"ok"}}`.

From now on, every merge to `main` deploys by itself after CI passes. A grey (skipped) Deploy run means that `API_DOMAIN` is not set on GitHub.

## 7. Deploy the frontend

1. On Vercel, import the GitHub repository and set **Root Directory** to `frontend`.
2. Add the environment variables:

   | Name | Value |
   |---|---|
   | `API_URL` | `https://YOUR-API-ADDRESS` |
   | `NEXT_PUBLIC_SOCKET_URL` | `https://YOUR-API-ADDRESS` |
   | `NEXT_PUBLIC_SITE_URL` | The Vercel address |

3. Deploy, then open `https://YOUR-VERCEL-ADDRESS/api/health`. The same answer proves that Vercel reaches AWS.
4. On the server, put the Vercel address into `WEB_URL` in `~/tracechain/.env` and apply it:

   ```bash
   cd ~/tracechain
   docker compose -f docker-compose.prod.yml up -d
   ```

After changing a variable on Vercel, redeploy there, because the values are read when the site is built.

## Useful commands on the server

Run them in `~/tracechain`.

| Goal | Command |
|---|---|
| See what is running | `docker compose -f docker-compose.prod.yml ps` |
| Read the backend's log | `docker compose -f docker-compose.prod.yml logs --tail 100 backend` |
| Check memory and disk | `free -h` and `df -h /` |

**Go back to an older version:** on GitHub, open **Actions → Deploy**, choose an older green run and press **Re-run all jobs**. This does not undo database changes.

## If something fails

| Problem | Likely reason |
|---|---|
| `Permission denied (publickey)` in the Deploy run | `EC2_SSH_KEY` is incomplete, or `EC2_USER` is not `ubuntu` |
| `Host key verification failed` | `EC2_HOST_KEY` or `EC2_HOST` is wrong |
| `There is no .env file` | Step 4 is not finished |
| `backend-1 is unhealthy` | The app does not start; read the backend's log |
| The last step, "Check the live API", fails | The name does not point to the Elastic IP, or ports 80 and 443 are closed |
| Login is refused on the live site | `WEB_URL` is not exactly the Vercel address |
