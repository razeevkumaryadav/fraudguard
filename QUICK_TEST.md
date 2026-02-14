# 🚀 Quick Test Guide - Verify System Works

## ⚡ Fastest Way to Test (3 Steps)

### Step 1: Verify System Integrity

```bash
cd fraudguard_web
python3 verify_system.py
```

**Expected output:**
```
======================================================================
 FraudGuard - System Verification
======================================================================

1. Checking Python version...
   ✅ Python 3.11

2. Checking file structure...
   ✅ manage.py
   ✅ requirements.txt
   ... (all files)

3. Checking Python syntax...
   ✅ core/utils.py
   ✅ core/views.py
   ... (all files)

4. Testing core imports...
   ✅ numpy
   ✅ pandas
   ✅ torch
   ... (all imports)

5. Testing core functions...
   ✅ Core functions imported
   ✅ Transaction generation works
   ✅ Hybrid scoring works
   ✅ Adjacency matrix creation works

6. Testing fraud detection simulation...
   Running simulation with 100 transactions...
   ✅ Simulation completed successfully
      Total: 100
      Flagged: 5
      Visualizations: 6

======================================================================
 ✅ ALL TESTS PASSED!
======================================================================

Your FraudGuard system is fully functional and ready to use!
```

**If you see this:** ✅ System is working! Continue to Step 2.

**If you see errors:**
- Missing dependencies → Run: `pip install -r requirements.txt`
- Import errors → Check Python version (need 3.11+)
- Syntax errors → Re-download the files

---

### Step 2: Run the Application

**Option A: Docker (Recommended)**

```bash
docker-compose up --build
```

Wait for:
```
fraudguard_web | Listening at: http://0.0.0.0:8000
```

**Option B: Python Directly**

```bash
# Install dependencies first
pip install -r requirements.txt

# Run migrations
python manage.py migrate

# Collect static files
python manage.py collectstatic --noinput

# Start server
python manage.py runserver
```

Wait for:
```
Starting development server at http://127.0.0.1:8000/
```

---

### Step 3: Test in Browser

1. **Open:** http://localhost:8000 (Docker) or http://127.0.0.1:8000 (Python)

2. **You should see:**
   - FraudGuard dashboard
   - Shield icon
   - Three model cards
   - Simulation form

3. **Run test simulation:**
   - Leave default: 1000 transactions
   - Click "Run Simulation"
   - Wait ~15 seconds

4. **Results page should show:**
   - 4 summary stat cards
   - 6 visualizations:
     - Risk Score Distribution
     - Anomaly Detection Scatter
     - Model Comparison
     - Feature Importance
     - Transaction Network Graph
     - Risk by Feature Categories
   - High-risk transactions table

**If all 6 charts appear:** ✅ **SUCCESS! System fully working!**

---

## 🔍 Troubleshooting

### Issue: verify_system.py fails at imports

**Solution:**
```bash
pip install -r requirements.txt --upgrade
```

### Issue: "Port 8000 already in use"

**Solution:**
```bash
# Find and kill process
lsof -ti:8000 | xargs kill -9  # Mac/Linux

# Or use different port
python manage.py runserver 8080
```

### Issue: Charts not appearing

**Check browser console (F12):**
- Look for errors
- Check Network tab for failed requests

**Then:**
```bash
# Collect static files again
python manage.py collectstatic --noinput

# Restart server
```

### Issue: Internal Server Error

**Check terminal for error message, common fixes:**

1. **Run migrations:**
   ```bash
   python manage.py migrate
   ```

2. **Set DEBUG=True for development:**
   ```python
   # In fraudguard/settings.py
   DEBUG = True
   ```

3. **Check logs:**
   - Docker: `docker-compose logs`
   - Python: Look at terminal output

---

## ✅ Success Checklist

After completing Quick Test:

- [ ] verify_system.py passes all 6 tests
- [ ] Server starts without errors
- [ ] Dashboard loads in browser
- [ ] Simulation completes successfully
- [ ] All 6 charts appear on results page
- [ ] High-risk transactions table shows data

**All checked?** 🎉 **Your system is production-ready!**

---

## 📊 What Each Test Verifies

### verify_system.py tests:

1. **Python Version** - Checks 3.11+
2. **File Structure** - All required files present
3. **Python Syntax** - No syntax errors
4. **Imports** - All dependencies installed
5. **Core Functions** - Logic works correctly
6. **Simulation** - End-to-end test with 100 transactions

### Browser test verifies:

1. **Web Server** - Django running correctly
2. **Templates** - HTML rendering
3. **Static Files** - CSS/images loading
4. **Views** - Request handling
5. **ML Pipeline** - Complete fraud detection
6. **Visualizations** - All charts generating

---

## 🎯 Performance Benchmarks

After system is working, test different sizes:

| Transactions | Expected Time |
|--------------|--------------|
| 100 | ~5 seconds |
| 500 | ~8 seconds |
| 1,000 | ~15 seconds |
| 5,000 | ~40 seconds |

If times are much longer:
- Reduce to 500 transactions
- Check system resources (RAM, CPU)
- Consider Docker resource allocation

---

## 📝 Quick Commands

```bash
# Verify system
python3 verify_system.py

# Run local
python manage.py runserver

# Run Docker
docker-compose up

# Run tests
python test_simulation.py

# Stop Docker
docker-compose down

# Rebuild Docker
docker-compose up --build --no-cache
```

---

**Ready to go? Run Step 1 now!** ✅
