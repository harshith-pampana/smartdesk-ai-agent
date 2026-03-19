# 🚀 SmartDesk — Cloud Run Deployment Guide (Beginner-Friendly)

## Prerequisites (One-Time Setup)

### Step 1: Create a Google Cloud Account
1. Go to https://cloud.google.com
2. Click **"Get started for free"** (you get $300 free credits)
3. Sign in with your Google account and enter billing info (you won't be charged)

### Step 2: Create a New Project
1. Go to https://console.cloud.google.com
2. Click the project dropdown at the top → **"New Project"**
3. Name it: `smartdesk-agent` → Click **Create**

### Step 3: Get Your Gemini API Key
1. Go to https://aistudio.google.com/app/apikey
2. Click **"Create API Key"**
3. Copy the key — you'll need it in Step 6

### Step 4: Install Google Cloud CLI
- **Windows**: Download from https://cloud.google.com/sdk/docs/install
- **Mac**: `brew install --cask google-cloud-sdk`
- **Linux**: `curl https://sdk.cloud.google.com | bash`

After installing, run:
```bash
gcloud init
gcloud auth login
```

---

## Deployment Steps

### Step 5: Enable Required APIs
```bash
gcloud services enable run.googleapis.com
gcloud services enable cloudbuild.googleapis.com
gcloud services enable artifactregistry.googleapis.com
```

### Step 6: Set Your Project
```bash
gcloud config set project smartdesk-agent
```

### Step 7: Deploy to Cloud Run (One Command!)
Navigate to your project folder and run:

```bash
cd smartdesk
gcloud run deploy smartdesk \
  --source . \
  --region asia-south1 \
  --allow-unauthenticated \
  --set-env-vars GEMINI_API_KEY=YOUR_GEMINI_API_KEY_HERE \
  --memory 512Mi \
  --cpu 1 \
  --max-instances 5
```

> ⚠️ Replace `YOUR_GEMINI_API_KEY_HERE` with your actual key from Step 3

### Step 8: Get Your Live URL
After deployment (takes ~2-3 minutes), you'll see:
```
Service URL: https://smartdesk-XXXX-em.a.run.app
```

That's your submission URL! 🎉

---

## Verification Checklist
- [ ] Visit the URL — you should see the SmartDesk chat interface
- [ ] Type a test message and get a response from Gemini
- [ ] URL is publicly accessible (no login required)
- [ ] Copy the URL for your submission form

---

## Troubleshooting

| Problem | Fix |
|---------|-----|
| "Permission denied" | Run `gcloud auth login` again |
| "API not enabled" | Run the Step 5 commands |
| No response from bot | Check your GEMINI_API_KEY is correct |
| Build fails | Make sure you're in the `smartdesk/` folder |

---

## Project Structure
```
smartdesk/
├── app.py              # Main Flask + Gemini agent
├── requirements.txt    # Python dependencies
├── Dockerfile          # Container config for Cloud Run
└── templates/
    └── index.html      # Chat UI
```
