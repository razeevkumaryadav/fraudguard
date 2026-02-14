# 📖 FraudGuard - Complete Setup Instructions

## Table of Contents
1. [Prerequisites](#prerequisites)
2. [Project Structure Setup](#project-structure-setup)
3. [Local Installation](#local-installation)
4. [Docker Installation](#docker-installation)
5. [Verification Steps](#verification-steps)
6. [Common Issues & Solutions](#common-issues--solutions)
7. [Next Steps](#next-steps)

---

## ✅ Prerequisites

### System Requirements

**Minimum**:
- Operating System: Linux, macOS, or Windows 10+
- RAM: 2GB available
- Disk Space: 5GB free
- Internet connection (for downloading dependencies)

**Recommended**:
- RAM: 4GB+ available
- Disk Space: 10GB free
- SSD storage

### Software Requirements

#### For Local Development:
- **Python 3.11 or higher** ([Download](https://www.python.org/downloads/))
- **pip** (usually comes with Python)
- **virtualenv** or **venv** (Python built-in)

#### For Docker Deployment:
- **Docker** ([Download](https://docs.docker.com/get-docker/))
- **docker-compose** (usually included with Docker Desktop)

### Verification Commands

```bash
# Check Python version
python3 --version  # Should show 3.11.x or higher

# Check pip
pip --version

# Check Docker (if using Docker)
docker --version
docker-compose --version
```

---

## 📁 Project Structure Setup

### Option A: Extract Provided Files

If you received the complete `fraudguard_web` folder:

```bash
# 1. Navigate to where you want the project
cd ~/projects  # or any directory you prefer

# 2. If you have a zip file, extract it
unzip fraudguard_web.zip
# OR if you have a tar.gz file
tar -xzf fraudguard_web.tar.gz

# 3. Navigate into the project
cd fraudguard_web

# 4. Verify structure
ls -la
# You should see:
# - manage.py
# - requirements.txt
# - Dockerfile
# - docker-compose.yml
# - fraudguard/ (directory)
# - core/ (directory)
# - etc.
```

### Option B: Manual Setup

If you're copying files individually:

```bash
# 1. Create main project directory
mkdir -p ~/projects/fraudguard_web
cd ~/projects/fraudguard_web

# 2. Create Django project structure
mkdir -p fraudguard
mkdir -p core/templates/core
mkdir -p core/static/css

# 3. Copy each file to its location
# (Refer to the file tree in README.md)

# 4. Make scripts executable
chmod +x manage.py run.sh dev.sh
```

---

## 💻 Local Installation

### Step-by-Step Guide

#### 1. Navigate to Project Directory

```bash
cd ~/projects/fraudguard_web
```

#### 2. Create Virtual Environment

**On Linux/macOS**:
```bash
python3 -m venv venv
```

**On Windows**:
```cmd
python -m venv venv
```

#### 3. Activate Virtual Environment

**On Linux/macOS**:
```bash
source venv/bin/activate
```

**On Windows (Command Prompt)**:
```cmd
venv\Scripts\activate.bat
```

**On Windows (PowerShell)**:
```powershell
venv\Scripts\Activate.ps1
```

**Verification**: Your prompt should now show `(venv)` at the beginning.

#### 4. Upgrade pip

```bash
pip install --upgrade pip
```

#### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

**Note**: This may take 5-10 minutes depending on your internet connection.

**Expected packages**:
- Django 5.1.4
- PyTorch 2.1.2
- scikit-learn 1.4.0
- pandas, numpy, matplotlib
- networkx, shap
- gunicorn

#### 6. Initialize Database

```bash
# Create database tables
python manage.py migrate
```

**Expected output**:
```
Operations to perform:
  Apply all migrations: admin, auth, contenttypes, sessions
Running migrations:
  Applying contenttypes.0001_initial... OK
  Applying auth.0001_initial... OK
  ...
```

#### 7. Collect Static Files

```bash
python manage.py collectstatic --noinput
```

**Expected output**:
```
128 static files copied to '/path/to/fraudguard_web/staticfiles'.
```

#### 8. Create Admin User (Optional)

```bash
python manage.py createsuperuser
```

Follow the prompts to create a username and password.

#### 9. Run Development Server

```bash
python manage.py runserver
```

**Expected output**:
```
Watching for file changes with StatReloader
Performing system checks...

System check identified no issues (0 silenced).
February 04, 2026 - 10:30:00
Django version 5.1.4, using settings 'fraudguard.settings'
Starting development server at http://127.0.0.1:8000/
Quit the server with CONTROL-C.
```

#### 10. Access Application

Open your web browser and navigate to:
```
http://127.0.0.1:8000
```

or

```
http://localhost:8000
```

You should see the FraudGuard dashboard!

---

## 🐳 Docker Installation

### Step-by-Step Guide

#### 1. Navigate to Project Directory

```bash
cd ~/projects/fraudguard_web
```

#### 2. Verify Docker Installation

```bash
docker --version
docker-compose --version
```

If Docker is not installed, install it:
- **macOS/Windows**: Download [Docker Desktop](https://www.docker.com/products/docker-desktop)
- **Linux**: Follow [official guide](https://docs.docker.com/engine/install/)

#### 3. Build Docker Image

```bash
docker-compose build
```

**Expected output**:
```
Building web
Step 1/12 : FROM python:3.11-slim
 ---> abc123def456
Step 2/12 : ENV PYTHONDONTWRITEBYTECODE=1
...
Successfully built abc123def456
Successfully tagged fraudguard_web:latest
```

**Note**: First build may take 5-10 minutes.

#### 4. Start Container

```bash
docker-compose up
```

**For background mode**:
```bash
docker-compose up -d
```

**Expected output**:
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
...
fraudguard_web | Starting Gunicorn server...
fraudguard_web | [INFO] Listening at: http://0.0.0.0:8000
```

#### 5. Access Application

Open your web browser and navigate to:
```
http://localhost:8000
```

#### 6. View Logs (if running in background)

```bash
docker-compose logs -f
```

Press `Ctrl+C` to stop viewing logs.

#### 7. Stop Container

```bash
docker-compose down
```

**To stop and remove volumes**:
```bash
docker-compose down -v
```

---

## ✔️ Verification Steps

### 1. Homepage Check

**URL**: `http://localhost:8000/` or `http://127.0.0.1:8000/`

**Expected**: 
- FraudGuard dashboard with shield icon
- Three feature boxes (Isolation Forest, Autoencoder, GNN)
- Simulation form with default 1000 transactions
- "Run Simulation" button

### 2. Run Test Simulation

**Steps**:
1. Leave default value (1000 transactions)
2. Click "Run Simulation"
3. Wait 10-20 seconds

**Expected Results Page**:
- Total transactions: 1000
- Flagged count: ~50 (approximately 5%)
- Fraud rate: ~5%
- Two charts (Risk histogram and Scatter plot)
- Table of high-risk transactions

### 3. Check Static Files

**URL**: `http://localhost:8000/static/css/custom.css`

**Expected**: CSS file content should display

### 4. Admin Panel (if you created superuser)

**URL**: `http://localhost:8000/admin/`

**Expected**: Django admin login page

---

## 🔧 Common Issues & Solutions

### Issue 1: Port 8000 Already in Use

**Error Message**:
```
Error: That port is already in use.
```

**Solution**:

**Option A - Use Different Port**:
```bash
python manage.py runserver 8080
# Access at http://localhost:8080
```

**Option B - Kill Process Using Port 8000**:

**On Linux/macOS**:
```bash
lsof -ti:8000 | xargs kill -9
```

**On Windows (PowerShell)**:
```powershell
Get-Process -Id (Get-NetTCPConnection -LocalPort 8000).OwningProcess | Stop-Process
```

### Issue 2: ModuleNotFoundError

**Error Message**:
```
ModuleNotFoundError: No module named 'django'
```

**Solution**:

1. Make sure virtual environment is activated:
   ```bash
   source venv/bin/activate  # Linux/macOS
   venv\Scripts\activate     # Windows
   ```

2. Reinstall dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### Issue 3: PyTorch Installation Fails

**Error Message**:
```
ERROR: Could not find a version that satisfies the requirement torch==2.1.2
```

**Solution**:

**For CPU-only systems**:
```bash
pip install torch==2.1.2 --index-url https://download.pytorch.org/whl/cpu
```

**Or install latest compatible version**:
```bash
pip install torch>=2.0.0
```

### Issue 4: Memory Error During Simulation

**Error Message**:
```
MemoryError: Unable to allocate array
```

**Solution**:

**Option A - Reduce Transactions**:
- Start with 500 transactions
- Gradually increase

**Option B - Increase Docker Memory**:
```yaml
# In docker-compose.yml
services:
  web:
    mem_limit: 8g  # Increase from 4g
```

Then rebuild:
```bash
docker-compose down
docker-compose build
docker-compose up
```

### Issue 5: Static Files Not Loading

**Error**: CSS not applied, page looks unstyled

**Solution**:

1. Collect static files:
   ```bash
   python manage.py collectstatic --noinput
   ```

2. Check `DEBUG` setting in `fraudguard/settings.py`:
   ```python
   DEBUG = True  # For development
   ```

3. Restart server

### Issue 6: Docker Build Fails

**Error Message**:
```
ERROR: failed to solve: process "/bin/sh -c pip install -r requirements.txt" did not complete successfully
```

**Solution**:

1. Clear Docker cache:
   ```bash
   docker system prune -a
   ```

2. Rebuild without cache:
   ```bash
   docker-compose build --no-cache
   ```

### Issue 7: Permission Denied (Linux/macOS)

**Error Message**:
```
Permission denied: './manage.py'
```

**Solution**:
```bash
chmod +x manage.py run.sh dev.sh
```

### Issue 8: Matplotlib Backend Error

**Error Message**:
```
UserWarning: Matplotlib is currently using agg, which is a non-GUI backend
```

**Solution**: This is **not an error**! It's expected. The `Agg` backend is used for server-side rendering without a display.

### Issue 9: Slow Simulation

**Symptom**: Simulation takes >1 minute for 1000 transactions

**Possible Causes & Solutions**:

1. **Low RAM**: Close other applications
2. **Slow CPU**: Reduce number of transactions
3. **First run**: System initializes models on first simulation (takes longer)
4. **Swap usage**: Check system memory with `top` or `htop`

---

## 🎯 Next Steps

### 1. Explore the Application

- Try different transaction counts (100, 500, 1000, 5000)
- Analyze the visualizations
- Review high-risk transactions table
- Compare fraud rates across simulations

### 2. Customize the System

**Modify ML weights** (`core/utils.py`):
```python
def compute_hybrid_score(iso_score, ae_score, gnn_score):
    # Change these weights
    return (ae_score * 0.25) + (iso_score * 0.25) + (gnn_score * 0.50)
```

**Adjust risk threshold** (`core/views.py`):
```python
# Change threshold from 70 to 80
df_test['is_high_risk'] = (hybrid_scores > 80).astype(int)
```

**Add more features** (`core/utils.py`):
```python
# In generate_synthetic_transactions()
'time_of_day': np.random.randint(0, 24, n_normal),
'device_id': np.random.randint(1000, 9999, n_normal),
```

### 3. Learn the Codebase

**Key Files to Study**:
1. `core/utils.py` - All ML logic (600 lines)
2. `core/views.py` - Request handling
3. `core/templates/core/dashboard.html` - UI
4. `fraudguard/settings.py` - Configuration

### 4. Deploy to Production

Follow the **DEPLOYMENT_GUIDE.md** for:
- Cloud deployment (AWS, Google Cloud, Azure)
- Kubernetes setup
- Nginx configuration
- SSL/HTTPS setup
- Database migration (PostgreSQL)

### 5. Extend the System

**Ideas**:
- Add user authentication
- Implement REST API
- Create historical analysis dashboard
- Add email alerts for high-risk transactions
- Integrate with real transaction systems
- Add model retraining capability
- Implement A/B testing for models

---

## 📚 Documentation Reference

| Document | Purpose |
|----------|---------|
| `README.md` | Project overview and quick start |
| `QUICKSTART.md` | Fastest way to get running |
| `DEPLOYMENT_GUIDE.md` | Production deployment details |
| This file | Complete setup instructions |

---

## 🆘 Getting Help

### Troubleshooting Checklist

Before asking for help, verify:

- [ ] Python version is 3.11+
- [ ] Virtual environment is activated
- [ ] All dependencies installed successfully
- [ ] Database migrations completed
- [ ] Static files collected
- [ ] Port 8000 is available
- [ ] No error messages in console

### Debug Mode

Enable detailed error messages:

1. Edit `fraudguard/settings.py`:
   ```python
   DEBUG = True
   ```

2. Restart server

3. Check browser console (F12) for JavaScript errors

4. Check terminal for Python errors

### Log Files

Check Django logs:
```bash
# Development server shows logs in terminal

# Docker logs
docker-compose logs -f web
```

---

## 🎉 Success Criteria

You've successfully set up FraudGuard when:

✅ Dashboard loads at `http://localhost:8000`  
✅ Simulation runs and completes  
✅ Charts display in results page  
✅ High-risk transactions table shows data  
✅ No error messages in console  

**Congratulations! You're ready to detect fraud! 🛡️**

---

## 📞 Support Channels

- **Documentation**: This guide + README.md
- **Code Review**: Check `core/utils.py` for ML implementation
- **Issues**: File issues with error logs and system details
- **Community**: Share your customizations and improvements

---

**Last Updated**: February 2026  
**Version**: 1.0.0  
**Tested On**: Ubuntu 22.04, macOS 13+, Windows 11
