# CareerCraft Deployment Guide

## Overview

CareerCraft is deployment-ready for:
- **Local Development**: SQLite + npm dev server
- **Staging**: PostgreSQL + Next.js build
- **Production**: Cloud platforms (Railway, Vercel, AWS, GCP)

---

## 1. Local Development Setup

See [QUICKSTART.md](QUICKSTART.md) for complete local setup.

```bash
./start.sh
```

Both services start on default ports.

---

## 2. Railway.app Deployment (Recommended)

### Why Railway?
- ✅ Simplest deployment for full-stack apps
- ✅ Free tier includes PostgreSQL
- ✅ Environment variable management
- ✅ One-click GitHub integration
- ✅ Auto-deploys on git push

### Step 1: Prepare Code for Deployment

```bash
# Ensure your code is committed to GitHub
git add .
git commit -m "Production ready"
git push origin main
```

### Step 2: Create Railway Project

1. Visit [railway.app](https://railway.app)
2. Click "New Project"
3. Select "Deploy from GitHub"
4. Authorize and select your repository
5. Railway auto-detects Python + Node.js

### Step 3: Configure PostgreSQL

1. Click "Add a service"
2. Select "PostgreSQL"
3. Railway creates database automatically
4. Copy connection string: `postgresql://...`

### Step 4: Set Environment Variables

In Railway dashboard, add environment variables:

**For Backend**:
```
DATABASE_URL=postgresql://user:password@host:port/dbname
SECRET_KEY=your-super-secret-key-min-32-chars
ACCESS_TOKEN_EXPIRE_MINUTES=480
FRONTEND_URL=https://your-domain.vercel.app
OPENAI_API_KEY=sk-xxxx (optional)
```

**For Frontend**:
```
NEXT_PUBLIC_API_URL=https://your-backend.railway.app
```

### Step 5: Deploy

1. Push code to GitHub
2. Railway auto-detects changes
3. Runs deployment pipeline:
   - Install dependencies
   - Run tests (if configured)
   - Build application
   - Start services
4. Services go live automatically

### Access Your App

- **Backend API**: `https://your-backend.railway.app`
- **Frontend**: `https://your-frontend.vercel.app` (via Vercel)
- **API Docs**: `https://your-backend.railway.app/docs`

---

## 3. Vercel + Railway Stack Deployment

Best practice: **Vercel for frontend, Railway for backend**

### Deploy Frontend to Vercel

#### Step 1: Push to GitHub
```bash
git push origin main
```

#### Step 2: Import to Vercel

1. Visit [vercel.com](https://vercel.com)
2. Click "Add New" → "Project"
3. Import from Git → Select your repo
4. Select "frontend" folder as root
5. Add environment variables:
   ```
   NEXT_PUBLIC_API_URL=https://your-railway-backend.app
   ```
6. Deploy

**Vercel automatically**:
- Installs npm dependencies
- Builds Next.js optimized version
- Deploys to CDN edge locations
- Provides HTTPS certificates
- Sets up continuous deployment

### Deploy Backend to Railway

Follow steps 1-5 from Railway section above.

### Result

```
Frontend: careercraft.vercel.app
Backend:  careercraft-api.railway.app
Database: PostgreSQL on Railway
```

---

## 4. Docker Deployment

### Build Docker Images

#### Backend Dockerfile
```dockerfile
# backend/Dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY backend/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY backend/app ./app

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

#### Frontend Dockerfile
```dockerfile
# frontend/Dockerfile
FROM node:18-alpine AS builder

WORKDIR /app

COPY frontend/package*.json ./
RUN npm install

COPY frontend/ .
RUN npm run build

FROM node:18-alpine

WORKDIR /app

COPY --from=builder /app/node_modules ./node_modules
COPY --from=builder /app/.next ./.next
COPY --from=builder /app/package*.json ./

EXPOSE 3000

CMD ["npm", "start"]
```

### Docker Compose

```yaml
# docker-compose.yml
version: '3.8'

services:
  postgres:
    image: postgres:15-alpine
    environment:
      POSTGRES_DB: careercraft
      POSTGRES_USER: ${DB_USER}
      POSTGRES_PASSWORD: ${DB_PASSWORD}
    volumes:
      - postgres_data:/var/lib/postgresql/data
    ports:
      - "5432:5432"

  backend:
    build:
      context: .
      dockerfile: backend/Dockerfile
    environment:
      DATABASE_URL: postgresql://${DB_USER}:${DB_PASSWORD}@postgres:5432/careercraft
      SECRET_KEY: ${SECRET_KEY}
      FRONTEND_URL: http://localhost:3000
    ports:
      - "8000:8000"
    depends_on:
      - postgres

  frontend:
    build:
      context: .
      dockerfile: frontend/Dockerfile
    environment:
      NEXT_PUBLIC_API_URL: http://localhost:8000
    ports:
      - "3000:3000"
    depends_on:
      - backend

volumes:
  postgres_data:
```

### Run with Docker Compose

```bash
# Create .env file
cp .env.example .env
# Edit .env with your secrets

# Start services
docker-compose up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down
```

---

## 5. AWS Deployment

### Option A: Elastic Beanstalk (Backend)

```bash
# Install EB CLI
brew install awsebcli

# Initialize
eb init -p python-3.11 careercraft-api

# Create environment
eb create careercraft-prod

# Deploy
git push origin main  # Auto-deploys if linked

# View logs
eb logs
```

### Option B: EC2 + RDS

1. **RDS PostgreSQL**:
   - Create DB instance (db.t3.micro free tier)
   - Get connection string
   - Create security group allowing access

2. **EC2 Instance**:
   - Ubuntu 22.04 LTS (t3.small)
   - Security group: allow SSH, HTTP, HTTPS

3. **Setup Backend**:
```bash
# SSH into EC2
ssh -i key.pem ubuntu@your-instance-ip

# Install dependencies
sudo apt update
sudo apt install python3.11 python3-pip git

# Clone repo
git clone https://github.com/yourname/careercraft.git
cd careercraft/backend

# Install requirements
pip install -r requirements.txt

# Create .env
nano .env  # Add DATABASE_URL, SECRET_KEY, etc.

# Run with supervisor
sudo apt install supervisor

# Create supervisor config
sudo nano /etc/supervisor/conf.d/careercraft.conf
```

4. **Supervisor Config**:
```ini
[program:careercraft-api]
directory=/home/ubuntu/careercraft/backend
command=/usr/bin/python3.11 -m uvicorn app.main:app --host 0.0.0.0 --port 8000
autostart=true
autorestart=true
stderr_logfile=/var/log/careercraft.err.log
stdout_logfile=/var/log/careercraft.out.log
```

5. **Nginx Reverse Proxy**:
```bash
sudo apt install nginx
sudo nano /etc/nginx/sites-available/careercraft
```

```nginx
upstream careercraft_api {
    server 127.0.0.1:8000;
}

server {
    listen 80;
    server_name api.careercraft.com;

    location / {
        proxy_pass http://careercraft_api;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    }
}
```

6. **Enable & Restart**:
```bash
sudo systemctl restart nginx
sudo supervisorctl reread
sudo supervisorctl update
sudo supervisorctl start careercraft-api
```

7. **SSL Certificate (Let's Encrypt)**:
```bash
sudo apt install certbot python3-certbot-nginx
sudo certbot --nginx -d api.careercraft.com
```

---

## 6. GCP Deployment

### Cloud Run (Backend)

```bash
# Build image
gcloud builds submit --tag gcr.io/YOUR_PROJECT/careercraft-api backend/

# Deploy
gcloud run deploy careercraft-api \
  --image gcr.io/YOUR_PROJECT/careercraft-api \
  --platform managed \
  --region us-central1 \
  --set-env-vars DATABASE_URL=postgresql://...,SECRET_KEY=...
```

### Cloud SQL (PostgreSQL)

```bash
# Create instance
gcloud sql instances create careercraft-db \
  --database-version POSTGRES_15 \
  --tier db-f1-micro

# Get connection string and add to Cloud Run env
```

### Firebase Hosting (Frontend)

```bash
# Install Firebase CLI
npm install -g firebase-tools

# Initialize
firebase init hosting

# Deploy
firebase deploy
```

---

## 7. Health Checks & Monitoring

### Backend Health Check

```bash
curl https://api.careercraft.com/health
```

Expected response:
```json
{"status": "ok"}
```

### Database Monitoring

```sql
-- Check active connections
SELECT datname, count(*) 
FROM pg_stat_activity 
GROUP BY datname;

-- Monitor slow queries
ALTER SYSTEM SET log_min_duration_statement = 1000;
```

### Frontend Performance

Use Vercel Analytics dashboard:
- Core Web Vitals
- Deployment history
- Error tracking

### Backend Logging

```python
# Add to backend/app/core/config.py
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
```

---

## 8. Database Migrations

### Setup Alembic (Future)

```bash
# Install
pip install alembic

# Initialize
alembic init alembic

# Create migration
alembic revision --autogenerate -m "Add user table"

# Apply
alembic upgrade head
```

### Current: Direct SQL

```bash
# Backup
pg_dump -U user -h host careercraft > backup.sql

# Restore
psql -U user -h host careercraft < backup.sql
```

---

## 9. Scaling Checklist

- [ ] Database replicas configured
- [ ] Read replicas for scaling queries
- [ ] Redis cache layer added
- [ ] CDN configured for static assets
- [ ] Load balancer in front of API
- [ ] Auto-scaling groups configured
- [ ] Backup & disaster recovery plan
- [ ] Monitoring & alerting setup
- [ ] Rate limiting configured
- [ ] DDoS protection enabled

---

## 10. Security Checklist

- [ ] All passwords securely stored (bcrypt)
- [ ] JWT tokens with expiration
- [ ] HTTPS/TLS enabled
- [ ] CORS properly configured
- [ ] Environment variables not in code
- [ ] SQL injection prevention (SQLAlchemy)
- [ ] CSRF protection enabled
- [ ] Rate limiting enabled
- [ ] Input validation on all endpoints
- [ ] Logging without sensitive data
- [ ] Regular dependency updates
- [ ] Security headers configured

---

## 11. Performance Optimization

### Backend
```python
# Add Redis caching
from redis import Redis
redis_client = Redis(host='localhost', port=6379)

# Cache DSA questions
@app.get("/dsa")
def get_dsa_questions():
    cached = redis_client.get("dsa_questions")
    if cached:
        return json.loads(cached)
    # Fetch from DB...
    redis_client.setex("dsa_questions", 3600, json.dumps(result))
    return result
```

### Frontend
```javascript
// Enable incremental static regeneration in Next.js
export const revalidate = 3600  // Revalidate every hour
```

---

## 12. Rollback Procedure

### Vercel
```bash
# View deployments
vercel list

# Rollback to previous
vercel rollback
```

### Railway
In Railway dashboard:
- Select service
- Click "Deployments"
- Click previous deployment → "Redeploy"

### Manual
```bash
# Revert to previous commit
git revert HEAD
git push origin main
```

---

## Environment Variables Checklist

**Backend (.env)**:
```
DATABASE_URL=postgresql://user:pass@host:5432/careercraft
SECRET_KEY=min-32-characters-super-secret-key
ACCESS_TOKEN_EXPIRE_MINUTES=480
FRONTEND_URL=https://careercraft.vercel.app
OPENAI_API_KEY=sk-xxxx (optional)
ENVIRONMENT=production
```

**Frontend (.env.local)**:
```
NEXT_PUBLIC_API_URL=https://api.careercraft.com
NEXT_PUBLIC_ENVIRONMENT=production
```

---

## Troubleshooting Deployment

### Backend won't start
```bash
# Check logs
docker logs container_id

# Verify DATABASE_URL
echo $DATABASE_URL

# Test connection
psql $DATABASE_URL -c "SELECT 1"
```

### Frontend can't reach API
```bash
# Check CORS
curl -H "Origin: https://careercraft.vercel.app" \
     https://api.careercraft.com/health

# Verify API_URL
console.log(process.env.NEXT_PUBLIC_API_URL)
```

### High database connections
```sql
-- Kill idle connections
SELECT pg_terminate_backend(pid) 
FROM pg_stat_activity 
WHERE state = 'idle' AND pid != pg_backend_pid();
```

---

## Support & Documentation

- **Architecture**: See [ARCHITECTURE.md](ARCHITECTURE.md)
- **API Reference**: See [API_REFERENCE.md](API_REFERENCE.md)
- **Quick Start**: See [QUICKSTART.md](QUICKSTART.md)
- **Swagger Docs**: `https://api.careercraft.com/docs`

---

**Last Updated**: April 27, 2024
**Version**: 1.0.0
**Status**: Production Ready
