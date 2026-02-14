# 🐳 Docker Local - One Page Quick Reference

## ⚡ 3 Commands to Start

```bash
cd fraudguard_web
docker-compose build
docker-compose up
```

**Access:** http://localhost:8000

---

## 🚀 Using the Helper Script (Easiest)

```bash
cd fraudguard_web
./docker_start.sh
```

**Choose option 1** (Build and start)

---

## 📋 Essential Commands

### Start Application
```bash
# Start and see logs
docker-compose up

# Start in background
docker-compose up -d
```

### Stop Application
```bash
docker-compose down
```

### View Logs
```bash
# All logs
docker-compose logs

# Follow logs (real-time)
docker-compose logs -f

# Last 50 lines
docker-compose logs --tail=50
```

### Rebuild
```bash
# Quick rebuild
docker-compose build

# Full clean rebuild
docker-compose down -v
docker-compose build --no-cache
docker-compose up
```

---

## 🔍 Common Tasks

### Check Status
```bash
docker-compose ps
```

### Create Admin User
```bash
docker-compose exec web python manage.py createsuperuser
```

### Run Django Commands
```bash
docker-compose exec web python manage.py [command]

# Examples:
docker-compose exec web python manage.py migrate
docker-compose exec web python manage.py collectstatic
```

### Access Container Shell
```bash
docker-compose exec web /bin/bash
```

### Restart Container
```bash
docker-compose restart
```

---

## 🐛 Quick Fixes

### Port 8000 in Use
**Edit docker-compose.yml:**
```yaml
ports:
  - "8080:8000"  # Change to 8080
```
**Access:** http://localhost:8080

### Out of Memory
**Docker Desktop → Settings → Resources → Memory → 4GB**

### Static Files Missing
```bash
docker-compose exec web python manage.py collectstatic --noinput
docker-compose restart
```

### Complete Reset
```bash
docker-compose down -v
docker system prune -a
docker-compose build --no-cache
docker-compose up
```

---

## 📊 What Gets Run

When you run `docker-compose up`:

1. **Builds image** from Dockerfile (if needed)
2. **Installs** Python packages
3. **Runs migrations** (creates database)
4. **Collects static files** (CSS, JS)
5. **Starts Gunicorn** server on port 8000

---

## ✅ Verify It's Working

**URL:** http://localhost:8000

**Should see:**
- ✅ FraudGuard dashboard
- ✅ Three model cards
- ✅ Simulation form
- ✅ Styled with Bootstrap

**Test:**
1. Enter 1000 transactions
2. Click "Run Simulation"
3. Wait 10-20 seconds
4. See results with charts

**Health check:** http://localhost:8000/health/

---

## 🎯 Daily Workflow

```bash
# Morning - Start
docker-compose up -d

# Work on code...
# (Edit files in your editor)

# View what's happening
docker-compose logs -f

# Evening - Stop
docker-compose down
```

---

## 📦 File Structure

```
fraudguard_web/
├── Dockerfile          ← Build instructions
├── docker-compose.yml  ← Orchestration config
├── run.sh             ← Startup script
├── docker_start.sh    ← Helper script
└── ...
```

---

## 🔧 Customization

### Change Port
**docker-compose.yml:**
```yaml
ports:
  - "8080:8000"
```

### Add Environment Variables
**docker-compose.yml:**
```yaml
environment:
  - DEBUG=True
  - SECRET_KEY=my-key
```

### Mount Code for Live Editing
**docker-compose.yml:**
```yaml
volumes:
  - ./core:/app/core
```

---

## 💡 Pro Tips

1. **Background mode:** Use `-d` flag
   ```bash
   docker-compose up -d
   ```

2. **Follow logs:** Use `-f` flag
   ```bash
   docker-compose logs -f
   ```

3. **Rebuild on change:** Use `--build` flag
   ```bash
   docker-compose up --build
   ```

4. **One command restart:**
   ```bash
   docker-compose restart
   ```

5. **Clean everything:**
   ```bash
   docker-compose down -v && docker-compose up --build
   ```

---

## 🆘 Troubleshooting

| Problem | Solution |
|---------|----------|
| Port in use | Change port in docker-compose.yml |
| Docker not running | Start Docker Desktop |
| Build fails | `docker-compose build --no-cache` |
| Out of memory | Increase Docker RAM (Settings) |
| Slow performance | Allocate more CPU cores |
| Container exits | Check logs: `docker-compose logs` |

---

## 📞 Quick Help

**Docker not installed?**
- Download: https://www.docker.com/products/docker-desktop

**Need detailed guide?**
- See: DOCKER_LOCAL.md

**Application issues?**
- Check: README.md

---

**Your fraud detection system running locally! 🛡️**

**Access:** http://localhost:8000
