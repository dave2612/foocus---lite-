# Fooocus-Lite

Minimal Stable Diffusion text-to-image app using 🤗 Diffusers + Gradio.

## Features
- Simple Gradio UI: prompt, negative prompt, steps, guidance scale, and seed.
- Saves generated images to the `outputs/` folder.

## Quickstart
```bash
# 1) Create and activate a virtual environment (Windows PowerShell example)
python -m venv .venv
.venv\Scripts\Activate.ps1

# 2) Install dependencies
pip install -r requirements.txt

# 3) Run the app
python app.py
```

By default the app loads a 1.5-style SD checkpoint via `runwayml/stable-diffusion-v1-5`.
You may need a GPU with ~6GB+ VRAM for decent speeds. On CPU it's slow.

## Push to GitHub
```bash
git init
git add .
git commit -m "init: fooocus-lite"
git branch -M main
git remote add origin <your_github_repo_url>
git push -u origin main
```