# FraudGuard - Real-time Fraud Detection System

**Version 1.2.1** - Production Ready ✅

A complete Django web application for real-time fraud detection using hybrid machine learning ensemble models.

---

## 🚀 Quick Start (Choose One)

### ⚡ Fastest Way - Verify & Run

```bash
# 1. Verify everything works
python3 verify_system.py

# 2. Start server
python manage.py runserver

# 3. Open browser
# http://127.0.0.1:8000
```

**See QUICK_TEST.md for detailed testing guide.**

### 🐳 Docker Way

```bash
docker-compose up --build
# http://localhost:8000
```

---

## ✨ Features

**Machine Learning:**
- Isolation Forest (30% weight) - Outlier detection
- Autoencoder (20% weight) - Reconstruction error
- Graph Neural Network (50% weight) - Pattern detection
- Hybrid ensemble scoring with 70+ threshold

**Visualizations (6 Charts):**
1. Risk Score Distribution
2. Anomaly Detection Scatter Plot
3. Model Comparison (3 models side-by-side)
4. Feature Importance Analysis
5. Transaction Network Graph
6. Risk by Feature Categories (4-panel)

**User Interface:**
- Modern Bootstrap 5 design
- Responsive dashboard
- Interactive simulations (100-50,000 transactions)
- Real-time results with charts

---

- **Backend**: Django 5.1+, Python 3.11+
- **ML Libraries**: scikit-learn, PyTorch, SHAP, NetworkX
- **Frontend**: Bootstrap 5, Bootstrap Icons
- **Deployment**: Docker, docker-compose, Gunicorn
- **Visualization**: Matplotlib (base64 encoded)

## 📁 Project Structure

```
fraudguard_web/
├── manage.py
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── run.sh
├── .dockerignore
├── fraudguard/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── core/
    ├── __init__.py
    ├── admin.py
    ├── apps.py
    ├── models.py
    ├── views.py
    ├── urls.py
    ├── utils.py              # All ML logic
    ├── templates/
    │   └── core/
    │       ├── base.html
    │       ├── dashboard.html
    │       └── results.html
    └── static/
        └── css/
            └── custom.css
```

## 🔧 Installation & Setup

### Option 1: Local Development

#### Prerequisites
- Python 3.11+
- pip
- virtualenv (recommended)

#### Steps

1. **Clone/Create Project Structure**
```bash
mkdir fraudguard_web
cd fraudguard_web
```

2. **Create Virtual Environment**
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install Dependencies**
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

4. **Run Migrations**
```bash
python manage.py migrate
```

5. **Collect Static Files**
```bash
python manage.py collectstatic --noinput
```

6. **Create Superuser (Optional)**
```bash
python manage.py createsuperuser
```

7. **Run Development Server**
```bash
python manage.py runserver
```

8. **Access Application**
Open browser and navigate to: `http://127.0.0.1:8000`

### Option 2: Docker Deployment (Recommended for Production)

#### Prerequisites
- Docker
- docker-compose

#### Steps

1. **Build Docker Image**
```bash
docker-compose build
```

2. **Run Container**
```bash
docker-compose up
```

3. **Access Application**
Open browser and navigate to: `http://localhost:8000`

4. **Stop Container**
```bash
docker-compose down
```

## 🎯 Usage

1. **Access Dashboard**: Navigate to the homepage
2. **Configure Simulation**: Enter number of transactions (100-50,000)
3. **Run Simulation**: Click "Run Simulation" button
4. **View Results**: Analyze:
   - Total transactions and flagged count
   - Risk score distribution histogram
   - Anomaly detection scatter plot
   - High-risk transaction table

## 🔬 ML Model Details

### Feature Engineering
- **Amount**: Transaction value ($)
- **is_cnp**: Card-Not-Present flag (0/1)
- **Velocity**: Transaction frequency
- **Location Diff**: Geographic distance from previous transaction (km)

### Hybrid Scoring Formula
```
Risk Score = (AE_score × 20) + (ISO_score × 30) + (GNN_score × 50)
```

Transactions with `Risk Score > 70` are flagged as high-risk.

### Model Training
- **Training Dataset**: 250,000 synthetic transactions
- **Fraud Ratio**: 5% fraudulent transactions
- **Isolation Forest**: 100 estimators, 10% contamination
- **Autoencoder**: 4→8→4→2 encoder, 2→4→8→4 decoder, 50 epochs
- **GNN**: 2-layer message passing network, 50 epochs

## 🐛 Troubleshooting

### Issue: Memory Error
**Solution**: Reduce number of transactions or increase Docker memory limit
```yaml
# In docker-compose.yml
mem_limit: 8g  # Increase from 4g
```

### Issue: Matplotlib Backend Error
**Solution**: Already configured with `Agg` backend in `utils.py`
```python
import matplotlib
matplotlib.use('Agg')
```

### Issue: Long Processing Time
**Solution**: 
- Use fewer transactions for testing
- System processes ~1000 transactions in 10-20 seconds
- 50,000 transactions may take 2-3 minutes

### Issue: Docker Build Fails
**Solution**: 
```bash
# Clear Docker cache
docker system prune -a

# Rebuild without cache
docker-compose build --no-cache
```

### Issue: Static Files Not Loading
**Solution**:
```bash
# Collect static files again
python manage.py collectstatic --noinput

# For Docker
docker-compose exec web python manage.py collectstatic --noinput
```

## 🔒 Security Notes

- Change `SECRET_KEY` in production (set via environment variable)
- Set `DEBUG=False` in production
- Use HTTPS in production (update security settings in `settings.py`)
- Implement rate limiting for simulation endpoint
- Add authentication for admin access

## 📊 Performance Optimization

- Models are trained once and cached globally
- Graph operations limited to 5,000 nodes
- SHAP explanations use KMeans clustered background
- Memory cleanup via `gc.collect()` after simulations
- Base64 image encoding for efficient visualization delivery

## 🚀 Future Enhancements

- [ ] Real database integration (PostgreSQL)
- [ ] Historical simulation storage
- [ ] User authentication and multi-tenancy
- [ ] API endpoints for programmatic access
- [ ] Real-time streaming fraud detection
- [ ] Enhanced SHAP visualizations
- [ ] Model retraining pipeline
- [ ] Advanced graph visualizations with D3.js

## 📄 License

This project is provided as-is for educational and demonstration purposes.

## 👨‍💻 Author

Built with ❤️ using Django, PyTorch, and scikit-learn.

---

**Note**: This is a demonstration system using synthetic data. For production use, integrate with real transaction data sources and implement proper security measures.
