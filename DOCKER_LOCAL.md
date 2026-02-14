# 🐳 Run FraudGuard with Docker Locally

## Complete Guide for Local Docker Deployment

This guide shows you how to run FraudGuard on your local machine using Docker.

---

## 📋 Prerequisites

### 1. Install Docker Desktop

**Download and install for your OS:**

- **Windows:** https://docs.docker.com/desktop/install/windows-install/
- **Mac:** https://docs.docker.com/desktop/install/mac-install/
- **Linux:** https://docs.docker.com/desktop/install/linux-install/

### 2. Verify Docker Installation

```bash
# Check Docker version
docker --version
# Should show: Docker version 20.x.x or higher

# Check Docker Compose
docker-compose --version
# Should show: Docker Compose version 2.x.x or higher

# Verify Docker is running
docker ps
# Should show empty list (no error)
```

---

## 🚀 Method 1: Using Docker Compose (Recommended)

### Step 1: Navigate to Project Directory

```bash
cd path/to/fraudguard_web

# Example on Windows:
# cd C:\Users\YourName\Downloads\fraudguard_web

# Example on Mac/Linux:
# cd ~/Downloads/fraudguard_web
```

### Step 2: Verify Files

```bash
# Check that these files exist
ls -la

# You should see:
# - Dockerfile
# - docker-compose.yml
# - manage.py
# - requirements.txt
```

### Step 3: Build Docker Image

```bash
docker-compose build
```

**Expected output:**
```
[+] Building 234.5s (14/14) FINISHED
 => [internal] load build definition from Dockerfile
 => => transferring dockerfile: 1.23kB
 => [internal] load .dockerignore
 => [internal] load metadata for docker.io/library/python:3.11-slim
 => [1/9] FROM docker.io/library/python:3.11-slim
 => [internal] load build context
 => => transferring context: 1.23MB
 => [2/9] WORKDIR /app
 => [3/9] RUN apt-get update && apt-get install -y gcc g++ libgomp1
 => [4/9] COPY requirements.txt /app/
 => [5/9] RUN pip install --no-cache-dir --upgrade pip
 => [6/9] COPY . /app/
 => [7/9] RUN mkdir -p /app/staticfiles /app/media
 => [8/9] RUN chmod +x /app/run.sh /app/run_render.sh
 => [9/9] RUN python manage.py collectstatic --noinput
 => exporting to image
 => => exporting layers
 => => writing image sha256:abc123...
 => => naming to docker.io/library/fraudguard_web
```

**Time:** 5-10 minutes (first time only)

### Step 4: Start the Application

```bash
docker-compose up
```

**Expected output:**
```
Creating network "fraudguard_web_default" with the default driver
Creating fraudguard_web ... done
Attaching to fraudguard_web
fraudguard_web | Starting FraudGuard application...
fraudguard_web | Running database migrations...
fraudguard_web | Operations to perform:
fraudguard_web |   Apply all migrations: admin, auth, contenttypes, sessions
fraudguard_web | Running migrations:
fraudguard_web |   Applying contenttypes.0001_initial... OK
fraudguard_web |   Applying auth.0001_initial... OK
fraudguard_web |   Applying admin.0001_initial... OK
fraudguard_web |   Applying admin.0002_logentry_remove_auto_add... OK
fraudguard_web |   Applying admin.0003_logentry_add_action_flag_choices... OK
fraudguard_web |   Applying contenttypes.0002_remove_content_type_name... OK
fraudguard_web |   Applying auth.0002_alter_permission_name_max_length... OK
fraudguard_web |   ... (more migrations)
fraudguard_web | Collecting static files...
fraudguard_web | 128 static files copied to '/app/staticfiles'.
fraudguard_web | Starting Gunicorn server...
fraudguard_web | [2026-02-04 10:30:00 +0000] [1] [INFO] Starting gunicorn 21.2.0
fraudguard_web | [2026-02-04 10:30:00 +0000] [1] [INFO] Listening at: http://0.0.0.0:8000 (1)
fraudguard_web | [2026-02-04 10:30:00 +0000] [1] [INFO] Using worker: sync
fraudguard_web | [2026-02-04 10:30:00 +0000] [8] [INFO] Booting worker with pid: 8
fraudguard_web | [2026-02-04 10:30:00 +0000] [9] [INFO] Booting worker with pid: 9
```

**Look for:** "Listening at: http://0.0.0.0:8000" - This means it's running!

### Step 5: Access the Application

**Open your web browser and go to:**

```
http://localhost:8000
```

**Or:**

```
http://127.0.0.1:8000
```

You should see the FraudGuard dashboard! 🎉

### Step 6: Stop the Application

**To stop the container:**

Press `Ctrl + C` in the terminal where docker-compose is running

**Or in a new terminal:**

```bash
cd fraudguard_web
docker-compose down
```

---

## 🔄 Method 2: Run in Background (Detached Mode)

### Start in Background

```bash
docker-compose up -d
```

**Expected output:**
```
Creating network "fraudguard_web_default" with the default driver
Creating fraudguard_web ... done
```

### Check Status

```bash
docker-compose ps
```

**Expected output:**
```
       Name                     Command               State           Ports
---------------------------------------------------------------------------------
fraudguard_web      /app/run.sh                   Up      0.0.0.0:8000->8000/tcp
```

### View Logs

```bash
# View all logs
docker-compose logs

# Follow logs in real-time
docker-compose logs -f

# View last 50 lines
docker-compose logs --tail=50
```

### Stop Background Container

```bash
docker-compose down
```

---

## 🛠️ Method 3: Direct Docker Commands (No Compose)

### Build Image

```bash
docker build -t fraudguard:latest .
```

### Run Container

```bash
docker run -d \
  --name fraudguard \
  -p 8000:8000 \
  -e SECRET_KEY="your-secret-key-here" \
  -e DEBUG="True" \
  -e ALLOWED_HOSTS="*" \
  fraudguard:latest
```

### Check Status

```bash
docker ps
```

### View Logs

```bash
docker logs fraudguard

# Follow logs
docker logs -f fraudguard
```

### Stop and Remove

```bash
docker stop fraudguard
docker rm fraudguard
```

---

## 📊 Common Docker Commands Reference

### Container Management

```bash
# List running containers
docker ps

# List all containers (including stopped)
docker ps -a

# Start container
docker start fraudguard_web

# Stop container
docker stop fraudguard_web

# Restart container
docker restart fraudguard_web

# Remove container
docker rm fraudguard_web

# Force remove running container
docker rm -f fraudguard_web
```

### Image Management

```bash
# List images
docker images

# Remove image
docker rmi fraudguard_web

# Remove all unused images
docker image prune

# Remove all unused data (containers, images, networks)
docker system prune
```

### Logs and Debugging

```bash
# View logs
docker logs fraudguard_web

# Follow logs
docker logs -f fraudguard_web

# Last 100 lines
docker logs --tail=100 fraudguard_web

# Logs with timestamps
docker logs -t fraudguard_web
```

### Execute Commands in Container

```bash
# Open bash shell in container
docker exec -it fraudguard_web /bin/bash

# Run Django management command
docker exec fraudguard_web python manage.py migrate

# Create superuser
docker exec -it fraudguard_web python manage.py createsuperuser
```

---

## 🧪 Testing Your Local Deployment

### 1. Access Dashboard

**URL:** http://localhost:8000

**You should see:**
- FraudGuard logo and header
- Three model cards (Isolation Forest, Autoencoder, GNN)
- Simulation form with default 1000 transactions

### 2. Run Test Simulation

1. Leave default value (1000 transactions)
2. Click "Run Simulation"
3. Wait 10-20 seconds
4. Results page should show:
   - Total transactions: 1000
   - Flagged count: ~50 (about 5%)
   - Two charts (histogram and scatter plot)
   - Table of high-risk transactions

### 3. Check Health Endpoint

**URL:** http://localhost:8000/health/

**Expected response:** Plain text "OK"

### 4. Access Admin (Optional)

**First, create superuser:**
```bash
docker exec -it fraudguard_web python manage.py createsuperuser
```

**Then access:**

**URL:** http://localhost:8000/admin/

---

## 🐛 Troubleshooting

### Issue 1: Port 8000 Already in Use

**Error:**
```
Error starting userland proxy: listen tcp4 0.0.0.0:8000: bind: address already in use
```

**Solution A - Use Different Port:**

Edit `docker-compose.yml`:
```yaml
services:
  web:
    ports:
      - "8080:8000"  # Change 8000 to 8080
```

Then access at: http://localhost:8080

**Solution B - Kill Process Using Port:**

**On Mac/Linux:**
```bash
lsof -ti:8000 | xargs kill -9
```

**On Windows (PowerShell):**
```powershell
Get-Process -Id (Get-NetTCPConnection -LocalPort 8000).OwningProcess | Stop-Process -Force
```

### Issue 2: Docker Daemon Not Running

**Error:**
```
Cannot connect to the Docker daemon at unix:///var/run/docker.sock
```

**Solution:**
- Start Docker Desktop application
- Wait for "Docker Desktop is running" indicator
- Try command again

### Issue 3: Build Fails - No Space Left

**Error:**
```
no space left on device
```

**Solution:**
```bash
# Remove unused Docker data
docker system prune -a

# Remove unused volumes
docker volume prune
```

### Issue 4: Container Exits Immediately

**Check logs:**
```bash
docker-compose logs
```

**Common causes:**
- Python syntax error
- Missing dependencies
- Database migration issue

**Solution:**
```bash
# Rebuild from scratch
docker-compose down -v
docker-compose build --no-cache
docker-compose up
```

### Issue 5: Static Files Not Loading

**Symptoms:** Page loads but no CSS/styling

**Solution:**
```bash
# Exec into container
docker exec -it fraudguard_web /bin/bash

# Inside container, collect static files
python manage.py collectstatic --noinput

# Exit container
exit

# Restart
docker-compose restart
```

### Issue 6: Memory Issues During Simulation

**Error:** Container crashes when running simulation

**Solution:**

**Increase Docker memory limit:**

1. Open Docker Desktop
2. Settings → Resources → Memory
3. Increase to 4GB or more
4. Click "Apply & Restart"

**Or limit simulation size:**

Edit `core/views.py`:
```python
# Line ~25
if n_transactions > 5000:
    messages.error(request, 'Maximum 5000 transactions for Docker')
    return redirect('core:dashboard')
```

### Issue 7: Slow Performance

**Cause:** Docker on Windows/Mac uses virtualization

**Solutions:**
- Allocate more CPU cores (Docker Desktop → Settings → Resources)
- Allocate more RAM (minimum 4GB)
- Use smaller simulations (500-1000 transactions)

---

## 🔧 Advanced Configuration

### Custom Environment Variables

Edit `docker-compose.yml`:

```yaml
services:
  web:
    environment:
      - SECRET_KEY=my-custom-secret-key
      - DEBUG=True
      - ALLOWED_HOSTS=localhost,127.0.0.1
      - MAX_TRANSACTIONS=10000
```

### Volume Mounting for Development

**Edit `docker-compose.yml`:**

```yaml
services:
  web:
    volumes:
      - ./core:/app/core  # Mount core app for live editing
      - ./fraudguard:/app/fraudguard
      - ./staticfiles:/app/staticfiles
```

**Now code changes are reflected immediately without rebuild!**

### Use PostgreSQL Instead of SQLite

**Add to `docker-compose.yml`:**

```yaml
services:
  web:
    depends_on:
      - db
    environment:
      - DATABASE_URL=postgresql://postgres:password@db:5432/fraudguard
  
  db:
    image: postgres:15
    environment:
      - POSTGRES_DB=fraudguard
      - POSTGRES_PASSWORD=password
    volumes:
      - postgres_data:/var/lib/postgresql/data

volumes:
  postgres_data:
```

---

## 📝 Complete Workflow

### Daily Development

```bash
# Start
docker-compose up -d

# View logs
docker-compose logs -f

# Make code changes...
# (Changes auto-reload if DEBUG=True)

# Stop
docker-compose down
```

### Clean Rebuild

```bash
# Stop and remove everything
docker-compose down -v

# Remove old image
docker rmi fraudguard_web

# Rebuild
docker-compose build --no-cache

# Start fresh
docker-compose up
```

### Backup Data

```bash
# Export database
docker exec fraudguard_web python manage.py dumpdata > backup.json

# Backup static files
docker cp fraudguard_web:/app/staticfiles ./staticfiles_backup
```

---

## 🎯 Quick Reference Card

### Start Application
```bash
cd fraudguard_web
docker-compose up
```

### Access Application
```
http://localhost:8000
```

### Stop Application
```bash
docker-compose down
```

### View Logs
```bash
docker-compose logs -f
```

### Rebuild
```bash
docker-compose build
```

### Clean Restart
```bash
docker-compose down -v
docker-compose up --build
```

---

## ✅ Success Checklist

After running `docker-compose up`, verify:

- [ ] No error messages in terminal
- [ ] See "Listening at: http://0.0.0.0:8000"
- [ ] Can access http://localhost:8000
- [ ] Dashboard loads with styling
- [ ] Can run simulation successfully
- [ ] Results page shows charts and data
- [ ] Health check works: http://localhost:8000/health/

---

## 🎉 You're Running!

**Your fraud detection system is now running locally in Docker!**

**Features:**
- ✅ Isolated environment
- ✅ Easy to start/stop
- ✅ Reproducible setup
- ✅ Production-like environment
- ✅ No Python environment conflicts

**Next Steps:**
1. Run simulations with different transaction counts
2. Modify code and see changes
3. Deploy to production (Render, AWS, etc.)
4. Add custom features

---

## 📞 Need Help?

**Docker Issues:**
- Docker docs: https://docs.docker.com
- Docker Desktop: https://docs.docker.com/desktop/

**Application Issues:**
- Check logs: `docker-compose logs`
- Exec into container: `docker exec -it fraudguard_web /bin/bash`
- Review README.md

---

**Happy fraud detection! 🛡️**
