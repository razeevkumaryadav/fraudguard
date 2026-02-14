# 🚀 FraudGuard - Quick Start Guide

## Fastest Way to Get Started

### Method 1: Docker (Recommended - 3 steps)

```bash
# 1. Navigate to project directory
cd fraudguard_web

# 2. Build and run with Docker
docker-compose up --build

# 3. Open browser
# Visit: http://localhost:8000
```

That's it! The application will be running with all ML models pre-trained.

---

### Method 2: Local Development (5 steps)

```bash
# 1. Navigate to project directory
cd fraudguard_web

# 2. Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Setup database
python manage.py migrate
python manage.py collectstatic --noinput

# 5. Run development server
python manage.py runserver

# Open browser and visit: http://127.0.0.1:8000
```

---

### Method 3: Using Helper Script (Interactive)

```bash
# 1. Navigate to project directory
cd fraudguard_web

# 2. Run development helper
./dev.sh

# Follow the interactive prompts to:
# - Setup environment (option 1)
# - Run server (option 2)
# - Or run with Docker (option 3)
```

---

## First-Time Usage

1. **Access Dashboard**: Open browser to `http://localhost:8000` or `http://127.0.0.1:8000`

2. **Run Your First Simulation**:
   - Default: 1,000 transactions
   - Click "Run Simulation"
   - Wait 10-20 seconds

3. **View Results**:
   - See total transactions and fraud rate
   - Analyze risk distribution histogram
   - Review anomaly scatter plot
   - Check high-risk transactions table

4. **Try Different Scenarios**:
   - 100 transactions: Fast testing (~5 seconds)
   - 5,000 transactions: Medium load (~30 seconds)
   - 50,000 transactions: Full simulation (~2-3 minutes)

---

## System Requirements

**Minimum**:
- Python 3.11+
- 2GB RAM
- 2GB disk space

**Recommended**:
- Python 3.11+
- 4GB+ RAM
- 5GB disk space
- Docker (for containerized deployment)

---

## Troubleshooting Quick Fixes

### Port 8000 Already in Use
```bash
# Use different port
python manage.py runserver 8080

# Or kill existing process
lsof -ti:8000 | xargs kill -9  # macOS/Linux
```

### Docker Memory Issues
```bash
# Increase Docker memory limit
# Docker Desktop > Settings > Resources > Memory > 4GB+
```

### Slow Simulations
```bash
# Start with fewer transactions
# Use 500-1000 for testing
# System processes ~1000 txns in 10-20 seconds
```

### Module Not Found Errors
```bash
# Reinstall dependencies
pip install --upgrade pip
pip install -r requirements.txt --force-reinstall
```

---

## Quick Commands Reference

```bash
# Local Development
python manage.py runserver              # Start dev server
python manage.py migrate               # Run migrations
python manage.py collectstatic         # Collect static files
python manage.py createsuperuser       # Create admin user

# Docker
docker-compose up                      # Start containers
docker-compose up --build              # Rebuild and start
docker-compose down                    # Stop containers
docker-compose logs -f                 # View logs

# Development
source venv/bin/activate               # Activate venv (Linux/macOS)
venv\Scripts\activate                  # Activate venv (Windows)
deactivate                            # Deactivate venv
```

---

## What You Get

✅ **3 ML Models**: Isolation Forest + Autoencoder + GNN  
✅ **Real-time Detection**: Process up to 50K transactions  
✅ **Interactive Dashboard**: Bootstrap 5 responsive UI  
✅ **Visualizations**: Charts rendered as base64 images  
✅ **Production-Ready**: Docker + Gunicorn deployment  
✅ **Explainable AI**: SHAP integration (built-in)  

---

## Next Steps

1. **Explore the Code**: Check `core/utils.py` for ML implementation
2. **Customize Models**: Adjust weights in `compute_hybrid_score()`
3. **Add Features**: Extend transaction features in `generate_synthetic_transactions()`
4. **Deploy**: Use Docker for production deployment
5. **Scale**: Add Redis caching, PostgreSQL database

---

## Support

- **Documentation**: See README.md for full details
- **Issues**: Check troubleshooting section in README.md
- **Code**: All ML logic in `core/utils.py`
- **UI**: Templates in `core/templates/core/`

---

**Happy Fraud Detection! 🛡️**
