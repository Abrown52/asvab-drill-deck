# Deploy ASVAB App (Public Link)

This app is ready for deployment and will use the platform `PORT` automatically.

## Option A: Render (recommended)
1. Push this folder to a GitHub repo.
2. In Render, choose **New +** -> **Blueprint**.
3. Connect your repo and deploy.
4. Render reads `render.yaml` and creates the web service.
5. Use the generated `https://...onrender.com` URL on any Wi-Fi or cellular network.

Notes:
- User accounts/history are stored in `data/users.json`.
- Free mode uses ephemeral storage, so `data/users.json` can reset on redeploy/restart.
- For persistent accounts/history on Render, attach a paid persistent disk or move data to an external database.

## Option B: Railway
1. Push to GitHub.
2. In Railway, create a new project from repo.
3. Railway will run `Procfile` (`web: python3 iosapp.py`).
4. Open the generated public domain.

## Local still works
```bash
python3 iosapp.py
```
