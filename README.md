# Gold.ai — AI Film Studio website prototype

Brand name: **Gold.ai**.

## Current prototype
- Shared Master Prompt
- Separate Image Studio and Video Studio tabs
- Production Library saved in this browser
- Visual style, aspect ratio, image count, clip duration and camera controls
- Responsive dark-and-gold interface

## Preview limitation
Buttons currently prepare and save preview requests only. They do not render real images or videos and do not call an AI provider. Real generation needs secure server-side API integrations and may require paid credits. Never put API keys in the browser HTML.

## Preview locally
Open `index.html` in a modern browser.

## Publish a free static preview
1. Create a GitHub repository named `gold-ai`.
2. Upload `index.html` to its root.
3. Open Settings → Pages.
4. Choose Deploy from a branch, select `main` and `/ (root)`, then Save.
5. Wait for GitHub Pages to publish the website.

Next stage: build the secure backend, connect image and video generation services, and add cloud media storage.
