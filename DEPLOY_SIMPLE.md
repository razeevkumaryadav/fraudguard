# 🎯 Deploy to Render - SIMPLEST METHOD (No GitHub)

## 3 Commands - That's It!

---

## Method A: Using Render CLI (Recommended)

### Step 1: Install Render CLI

**macOS:**
```bash
brew install render
```

**Linux:**
```bash
curl -fsSL https://render.com/cli/install.sh | sh
```

**Windows:**
```powershell
iwr https://render.com/cli/install.ps1 -useb | iex
```

### Step 2: Login to Render

```bash
render login
```

This opens your browser - just click "Authorize"

### Step 3: Deploy

```bash
cd fraudguard_web
./deploy_render.sh
```

**OR manually:**
```bash
cd fraudguard_web
render up
```

### That's It! ✅

Your app will be live at: `https://fraudguard.onrender.com`

**Time:** 10-15 minutes

---

## Method B: Using Automated Script (Easiest)

### Just Run One Command:

```bash
cd fraudguard_web
./deploy_render.sh
```

The script will:
- ✅ Check if Render CLI is installed
- ✅ Login to Render if needed
- ✅ Create render.yaml config
- ✅ Deploy your app
- ✅ Show you the live URL

**Total time:** 10-15 minutes (mostly waiting for build)

---

## Method C: Docker Hub + Render Dashboard (No CLI)

### Step 1: Build & Push to Docker Hub

```bash
cd fraudguard_web

# Login to Docker Hub (create account at hub.docker.com first)
docker login

# Build
docker build -t YOUR_DOCKERHUB_USERNAME/fraudguard:latest .

# Push
docker push YOUR_DOCKERHUB_USERNAME/fraudguard:latest
```

### Step 2: Deploy on Render

1. Go to https://dashboard.render.com
2. Click "New +" → "Web Service"
3. Select "Deploy an existing image"
4. Image URL: `YOUR_DOCKERHUB_USERNAME/fraudguard:latest`
5. Configure:
   ```
   Name: fraudguard
   Region: Oregon
   Instance Type: Free
   ```
6. Environment Variables:
   ```
   SECRET_KEY → Click "Generate"
   DEBUG → False
   ALLOWED_HOSTS → *
   PORT → 10000
   ```
7. Click "Create Web Service"

**Done!** Wait 5-10 minutes for deployment.

---

## Method D: Local Docker + Manual Upload

### Step 1: Export Docker Image

```bash
cd fraudguard_web

# Build image
docker build -t fraudguard:latest .

# Save to file
docker save fraudguard:latest > fraudguard-image.tar

# Compress (optional)
gzip fraudguard-image.tar
```

### Step 2: Upload to Server

**Not directly supported by Render free tier**

Instead, use Method C (Docker Hub) - it's free!

---

## 🎯 RECOMMENDED: Method A or B

**Why?**
- ✅ Fastest setup
- ✅ No Docker Hub account needed
- ✅ No manual configuration
- ✅ Easy updates: just run `render up` again
- ✅ Works from any computer

---

## 🔄 Updating Your App

After making changes to your code:

### Using Render CLI:
```bash
cd fraudguard_web
render up
```

### Using Script:
```bash
cd fraudguard_web
./deploy_render.sh
```

**That's it!** New version deploys automatically.

---

## 📊 What Gets Deployed?

When you run `render up`, it:

1. **Builds** Docker image locally
2. **Pushes** to Render's registry
3. **Deploys** with these settings:
   - Runtime: Docker
   - Port: 10000 (Render assigns this)
   - Plan: Free (512MB RAM)
   - Auto-SSL: Yes
   - Health check: /health/

4. **Sets** environment variables:
   - SECRET_KEY (auto-generated)
   - DEBUG=False
   - ALLOWED_HOSTS=*

5. **Starts** Gunicorn server

---

## ✅ Verification Steps

After deployment completes:

1. **Check Render Dashboard**
   - Go to https://dashboard.render.com
   - Find your "fraudguard" service
   - Status should show green "Live"

2. **Get Your URL**
   - Click on the service
   - URL shown at top: `https://fraudguard.onrender.com`

3. **Test App**
   - Open URL in browser
   - Should see FraudGuard dashboard
   - Try running a simulation (500 transactions)

4. **Check Logs**
   - Dashboard → Logs tab
   - Should see "Listening at: http://0.0.0.0:10000"

---

## 🐛 Troubleshooting

### "render: command not found"

**Fix:** Install Render CLI (see Step 1 above)

### "Docker daemon not running"

**Fix:** Start Docker Desktop

### "Authentication failed"

**Fix:** Run `render login` again

### Build takes forever

**Normal!** First build takes 10-15 minutes. Subsequent builds are faster (5-7 min).

### App shows "Application Error"

**Fix:** 
1. Check logs in Render dashboard
2. Wait 2-3 more minutes (might still be starting)
3. Try redeploying: `render up`

### Free tier out of memory

**Fix:**
- Reduce simulation to max 5000 transactions
- Upgrade to paid tier ($7/month for 2GB RAM)

---

## 💰 Pricing

**Free Tier:**
- ✅ 512 MB RAM
- ✅ Shared CPU
- ✅ 100 GB bandwidth/month
- ✅ Automatic SSL
- ⚠️ Sleeps after 15 min inactivity
- ⚠️ 750 hours/month

**Starter Tier ($7/month):**
- ✅ 2 GB RAM (4x more)
- ✅ Dedicated CPU
- ✅ No sleeping
- ✅ 400 GB bandwidth

---

## 🎓 Complete Example Session

```bash
# 1. Install CLI (one time only)
brew install render

# 2. Login (one time only)
render login

# 3. Navigate to project
cd ~/Downloads/fraudguard_web

# 4. Deploy
render up

# Wait 10-15 minutes...

# 5. Access your app
# https://fraudguard.onrender.com

# 6. Make changes later
nano core/utils.py

# 7. Redeploy
render up
```

**Total commands after initial setup:** Just 1 (`render up`)

---

## 🚀 Summary

**Absolute simplest method:**

```bash
# Install once
brew install render

# Login once  
render login

# Deploy (every time you want to update)
cd fraudguard_web
render up
```

**No GitHub. No complicated setup. No git knowledge needed.**

Just 3 commands and you're live! 🎉

---

## 📞 Need Help?

**Render CLI Docs:** https://render.com/docs/cli  
**Dashboard:** https://dashboard.render.com  
**Status:** https://status.render.com  

---

**Your fraud detection system - deployed in minutes! 🛡️**
