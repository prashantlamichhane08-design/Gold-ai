GOLD.AI BACKEND — PREVIEW MILESTONE

Upload the backend folder and render.yaml into the ROOT of your existing Gold-ai GitHub repository.

Files:
- render.yaml
- backend/__init__.py
- backend/main.py
- backend/requirements.txt

This backend saves image/video requests in preview mode only. It does not call any AI provider and cannot generate actual media yet. It requires no provider API keys and spends no AI credits.

After upload:
1. Open https://dashboard.render.com/
2. Sign in with GitHub and authorize Render.
3. Choose New > Blueprint.
4. Select repository prashantlamichhane08-design/Gold-ai.
5. Review the service named gold-ai-api and deploy it.
6. Render will create APP_API_TOKEN automatically. Keep it private.

Important: Render free service local storage is temporary, so saved SQLite jobs are for testing only. We'll connect persistent storage later.
