# Gold.ai Studio dashboard update

This update makes the Render service's root URL (`/`) show the Gold.ai dashboard instead of JSON. The dashboard sends Image and Video request records to the existing preview-only API at `/api/jobs`.

## Install into the existing GitHub repository
1. Open https://github.com/prashantlamichhane08-design/Gold-ai
2. Choose **Add file → Upload files**.
3. Upload `index.html` and the replacement `main.py` from this package into the repository root (not inside a folder).
4. Confirm that GitHub shows the existing `main.py` will be replaced and `index.html` will be added.
5. Commit the changes to the `main` branch.
6. Render should detect the commit and redeploy automatically. If it does not, open the Render service and choose **Manual Deploy → Deploy latest commit**.

Keep the existing Render build command and start command. The start command should run `uvicorn main:app --host 0.0.0.0 --port $PORT` if `main.py` is in the repository root.

## What this update does
- Serves the dashboard at `/`.
- Connects Image and Video request buttons to `POST /api/jobs`.
- Keeps preview mode enabled. It saves prompts only; it does not generate image/video files or spend credits.
- Leaves `/docs` and `/health` available.
