# Deploy now

## Fastest public setup

### Backend on Render
1. Create a GitHub repo and upload this folder.
2. In Render: New -> Web Service -> connect the repo.
3. Render will detect `render.yaml`, or set manually:
   - Root Directory: `backend`
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `gunicorn --bind 0.0.0.0:$PORT app:app`
4. Add environment variables from `.env.example`.
5. Deploy and copy the public `onrender.com` URL.

### Frontend on Cloudflare Pages
1. In Cloudflare Pages choose Create application.
2. Either import the repo and set:
   - Build command: `exit 0`
   - Build output directory: `web`
   Or use Direct Upload and upload the `web/` folder.
3. Open the deployed site, paste your backend URL, and save it.

## Important
- This pack is deployment-ready, but account creation, OAuth, billing, DNS, and secret entry still require your login.
- Do not commit real API keys to Git.
