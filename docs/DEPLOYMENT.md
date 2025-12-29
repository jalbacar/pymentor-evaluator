# 🚀 Deployment Guide - Python Code Quality Evaluator

## Streamlit Web App Deployment

### Prerequisites
- Python 3.9+
- Git account
- Streamlit Cloud account (free at https://streamlit.io/cloud)

---

## 📦 Option 1: Deploy to Streamlit Cloud (RECOMMENDED - FREE)

### Step 1: Prepare Repository
```bash
# Make sure you have these files:
# - streamlit_app.py
# - requirements_streamlit.txt
# - All code_review_crew modules

# Commit and push to GitHub
git add .
git commit -m "Add Streamlit web app"
git push origin main
```

### Step 2: Deploy on Streamlit Cloud

1. Go to https://streamlit.io/cloud
2. Sign in with GitHub
3. Click "New app"
4. Select your repository
5. Set:
   - **Main file path:** `code_review_crew/streamlit_app.py`
   - **Python version:** 3.11
   - **Requirements file:** `code_review_crew/requirements_streamlit.txt`
6. Click "Deploy"

### Step 3: Done! 🎉

Your app will be live at: `https://[your-app-name].streamlit.app`

**Important:** Users will need to provide their own API keys (OpenAI, Gemini, or OpenRouter)

---

## 🖥️ Option 2: Run Locally

### Installation
```bash
cd code_review_crew
pip install -r requirements_streamlit.txt
```

### Run
```bash
streamlit run streamlit_app.py
```

The app will open at: `http://localhost:8501`

---

## 🐳 Option 3: Docker Deployment

### Create Dockerfile
```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements_streamlit.txt .
RUN pip install --no-cache-dir -r requirements_streamlit.txt

COPY . .

EXPOSE 8501

CMD ["streamlit", "run", "streamlit_app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

### Build and Run
```bash
docker build -t code-evaluator .
docker run -p 8501:8501 code-evaluator
```

### Deploy to Cloud
```bash
# Push to Docker Hub
docker tag code-evaluator yourusername/code-evaluator
docker push yourusername/code-evaluator

# Deploy to any cloud provider (Railway, Render, AWS, etc.)
```

---

## 🌐 Option 4: Other Cloud Platforms

### Railway.app
```bash
# Install Railway CLI
npm install -g @railway/cli

# Login and deploy
railway login
railway init
railway up
```

### Render.com
1. Connect your GitHub repo
2. Create new "Web Service"
3. Set build command: `pip install -r requirements_streamlit.txt`
4. Set start command: `streamlit run streamlit_app.py --server.port=$PORT`

### Heroku
```bash
# Create Procfile
echo "web: streamlit run streamlit_app.py --server.port=$PORT" > Procfile

# Deploy
heroku create your-app-name
git push heroku main
```

---

## 💰 Cost Structure

### User Pays Model (Recommended)
- **Your cost:** $0/month (users provide their own API keys)
- **User cost:** ~$0.01-0.05 per evaluation
- **Hosting:** FREE on Streamlit Cloud

### Shared API Key Model (Not Recommended)
If you want to provide a shared API key:
- Set environment variables in Streamlit Cloud settings
- Implement rate limiting
- Add authentication
- **Your cost:** Variable based on usage

---

## 🔐 Security Best Practices

### 1. Never Commit API Keys
```bash
# Add to .gitignore
.env
*.key
secrets.toml
```

### 2. Use Streamlit Secrets (if providing shared key)
```toml
# .streamlit/secrets.toml (not committed)
OPENAI_API_KEY = "sk-..."
GOOGLE_API_KEY = "..."
```

### 3. Rate Limiting (Optional)
```python
# Add to streamlit_app.py
import streamlit as st
from datetime import datetime, timedelta

if 'last_eval' not in st.session_state:
    st.session_state.last_eval = datetime.now() - timedelta(minutes=5)

if datetime.now() - st.session_state.last_eval < timedelta(minutes=1):
    st.error("Please wait 1 minute between evaluations")
else:
    # Run evaluation
    st.session_state.last_eval = datetime.now()
```

---

## 📊 Monitoring Usage

### Track Evaluations
```python
# Add to streamlit_app.py
import json
from datetime import datetime

def log_evaluation(provider, level, success):
    log_entry = {
        'timestamp': datetime.now().isoformat(),
        'provider': provider,
        'level': level,
        'success': success
    }
    with open('usage_log.json', 'a') as f:
        f.write(json.dumps(log_entry) + '\n')
```

---

## 🎯 Recommended Setup for Production

1. **Deploy to Streamlit Cloud** (FREE)
2. **User provides API key** (ZERO cost for you)
3. **Add analytics** (optional - Google Analytics)
4. **Add feedback form** (optional - collect user feedback)

### Example Production URL Structure
```
https://python-code-evaluator.streamlit.app
```

---

## 🆘 Troubleshooting

### Issue: "Module not found"
**Solution:** Make sure all imports are in `requirements_streamlit.txt`

### Issue: "API key not working"
**Solution:** User needs to check their API key is valid and has credits

### Issue: "App is slow"
**Solution:** 
- Use GPT-3.5-turbo (not GPT-4)
- Reduce number of agents for lower levels
- Add caching

### Issue: "Out of memory"
**Solution:** Streamlit Cloud has 1GB RAM limit. Optimize code or upgrade plan.

---

## 📈 Scaling Considerations

### Free Tier Limits (Streamlit Cloud)
- 1 GB RAM
- 1 CPU core
- Unlimited users
- Unlimited apps

### If You Outgrow Free Tier
1. **Streamlit Teams** ($250/month) - More resources
2. **Self-host on AWS/GCP** - Full control
3. **Serverless (AWS Lambda)** - Pay per use

---

## 🎓 User Guide

Create a simple guide for your users:

```markdown
# How to Use

1. Get a FREE API key:
   - OpenAI: https://platform.openai.com/api-keys ($5 free credit)
   - Google Gemini: https://makersuite.google.com/app/apikey (FREE)
   - OpenRouter: https://openrouter.ai/keys (Pay as you go)

2. Paste your API key in the sidebar

3. Select your certification level (PCEP/PCAP/PCPP)

4. Paste your Python code

5. Click "Evaluate Code"

6. Download the recommendations file with examples

**Cost:** ~$0.01-0.05 per evaluation with your own API key
```

---

## ✅ Deployment Checklist

- [ ] Code pushed to GitHub
- [ ] requirements_streamlit.txt is complete
- [ ] .gitignore includes .env files
- [ ] Streamlit Cloud account created
- [ ] App deployed and tested
- [ ] User guide created
- [ ] Share link with users!

---

## 🎉 You're Done!

Your app is now live and users can evaluate their code using their own API keys.

**Zero cost for you, valuable service for students!**
