# 🚀 QUICK START GUIDE

## Step 1: Setup (5 minutes)

Open Terminal/Command Prompt and run:

### Windows:
```bash
cd financial-health-tool/backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

### Mac/Linux:
```bash
cd financial-health-tool/backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Step 2: Add API Key (1 minute)

Edit `backend/.env` and add your key:
```
ANTHROPIC_API_KEY=sk-ant-your-key-here
```

Get key from: https://console.anthropic.com/

## Step 3: Run Backend (30 seconds)

```bash
python app.py
```

Keep this terminal open!

## Step 4: Open Frontend (10 seconds)

Double-click: `frontend/index.html`

Or run:
- Mac: `open frontend/index.html`
- Windows: `start frontend/index.html`
- Linux: `xdg-open frontend/index.html`

## Step 5: Test (1 minute)

1. Click "Choose CSV File"
2. Select `data/sample_transactions.csv`
3. Click "Analyze Finances"
4. See the magic! ✨

---

## Commands Reference

**Start backend:**
```bash
cd backend
source venv/bin/activate  # or venv\Scripts\activate on Windows
python app.py
```

**Stop backend:**
Press `Ctrl+C` in the terminal

**Check if backend is running:**
Open browser: http://localhost:5000/api/health

---

## Troubleshooting

❌ **Port 5000 already in use?**
```bash
# Kill the process on port 5000 (Mac/Linux)
lsof -ti:5000 | xargs kill -9

# Windows
netstat -ano | findstr :5000
taskkill /PID <PID_NUMBER> /F
```

❌ **"Module not found" error?**
```bash
# Make sure virtual environment is activated
# Look for (venv) at start of terminal line
```

❌ **Frontend can't connect?**
- Check backend is running: http://localhost:5000/api/health
- Look for CORS errors in browser console (F12)

---

## What's Next?

After you get this working:

1. ✅ Create your own CSV with real data
2. ✅ Share with your team for feedback  
3. ✅ Check the README for improvement ideas
4. ✅ Start adding new features!

Good luck! 🎉
