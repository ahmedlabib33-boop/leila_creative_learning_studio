# Leila Creative Learning Studio

A professional Streamlit learning system for Leila to learn graphic design step by step through Canva, design principles, Photopea, AI image generation, ibisPaint, Photoshop, character design, and portfolio building.

The app follows this learning rule:

One concept, one tool, one practical output, one evaluation, one improvement.

## Install

```powershell
cd "<project-folder>\leila_creative_learning_studio"
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Run

```powershell
cd "<project-folder>\leila_creative_learning_studio"
streamlit run app.py
```

The app reads branding and default values from `.env` / environment variables through `modules/app_config.py`. The dedicated Streamlit port is configured in `.streamlit/config.toml` and can also be overridden in the run command.

```powershell
http://127.0.0.1:8642
```

Fixed-port run command:

```powershell
cd "<project-folder>\leila_creative_learning_studio"
streamlit run app.py --server.port 8642 --server.address 127.0.0.1
```

## Cloudflare Tunnel

Run:

```powershell
cd "<project-folder>\leila_creative_learning_studio"
.\TUNNEL.bat
```

`TUNNEL.bat` uses these environment variables when they are set:

- `APP_NAME`
- `APP_HOST`
- `APP_PORT`
- `CF_METRICS_URL`

Then it starts Cloudflare against the computed app URL:

```powershell
cloudflared tunnel --url http://%APP_HOST%:%APP_PORT% --protocol http2
```

The public `trycloudflare.com` URL changes every time a quick tunnel starts. Read the URL printed in the tunnel window.

## Optional AI Connection

Copy `.env.example` to `.env` and set:

```powershell
APP_NAME=Leila Creative Learning Studio
STUDENT_NAME=Leila
DEFAULT_DAILY_MINUTES=45
OPENAI_API_KEY=your_openai_api_key_here
OPENAI_BASE_URL=https://api.openai.com/v1
OPENAI_MODEL=gpt-5-chat-latest
DEEPSEEK_API_KEY=your_key_here
DEEPSEEK_BASE_URL=https://api.deepseek.com
DEEPSEEK_MODEL=deepseek-chat
```

The app uses ChatGPT/OpenAI first when `OPENAI_API_KEY` is configured, then DeepSeek as backup when `DEEPSEEK_API_KEY` is configured. If neither key exists, AI Coach switches to offline teacher responses. The Settings page is locked to only `Current level` and `Daily available minutes`.

## Features

- Slide-based Leila Creative Learning Studio with Canva, Photopea, AI, ibisPaint, Photoshop, character design, portfolio, evaluation, and analytics.
- New `Creative Design Academy — 10 Module Professional Track` slide with a complete beginner-to-portfolio curriculum.
- Academy dashboard, Module 1 to Module 10 pages, practice projects, prompt library, video library, course links, and export center.
- Progress tracking through `st.session_state` checkboxes and module completion percentages.
- Generated visual diagrams for Canva layouts, color rules, masks, prompts, drawing layers, mixed-media workflows, character design, movie posters, Midjourney consistency, and portfolio case studies.
- Word report export for each academy module using `python-docx`.
- Full ZIP export for all 10 academy Word modules plus a master index.

## Creative Design Academy Structure

```text
creative_design_academy/
├── academy_page.py
├── data/
│   └── modules.py
├── components/
│   ├── cards.py
│   ├── layout.py
│   ├── progress.py
│   ├── video_player.py
│   └── visual_blocks.py
├── exporters/
│   ├── word_exporter.py
│   └── zip_exporter.py
└── assets/
    └── generated_visuals/
```

Generated Word and ZIP files are saved to:

```text
outputs/
```

Course links are provider search links where exact free access cannot be guaranteed. Course availability, free access, and video availability may change by country, provider, account, or platform policy.

## Complete Run Prompt

```powershell
cd "C:\Users\pc\OneDrive\Documents\Graphic Design\leila_creative_learning_studio"
pip install -r requirements.txt
streamlit run app.py
```

## No-Git GitHub Sync

This project includes a GitHub REST API sync tool that does not use Git.

Target repository:

```text
ahmedlabib33-boop/leila_creative_learning_studio
```

Create a GitHub Personal Access Token with repository contents read/write permission, then run one of these:

One-time upload:

```powershell
cd "C:\Users\pc\OneDrive\Documents\Graphic Design\leila_creative_learning_studio"
.\UPLOAD_NOW_NO_GIT.ps1
```

Continuous auto-sync watcher:

```powershell
cd "C:\Users\pc\OneDrive\Documents\Graphic Design\leila_creative_learning_studio"
.\WATCH_AUTO_SYNC_NO_GIT.ps1
```

The watcher scans the local folder every 30 seconds and uploads changed files directly to GitHub through the API. It syncs text and binary files, including PNG and DOCX assets. It excludes runtime outputs, logs, local databases, `.env`, caches, and Python bytecode.

- Home dashboard with progress, tasks, portfolio metrics, motivation, and charts
- Learning roadmap with the required 10-step sequence
- Canva Studio with built-in model canvases, guided edits, template analysis, and teacher-led saving
- Design Principles with bad/good examples and practical tasks
- Photopea Lab with built-in layer models, before/after examples, and Photoshop readiness
- AI Creative Lab with prompt builder, ethics note, and optional AI prompt improvement
- ibisPaint Drawing Lab with brush, layer, stabilizer, and PNG asset practice
- Photoshop Workflow focused on essential non-destructive design workflow
- Character Design Studio with shape, silhouette, color, expression, outfit, pose, and backstory
- Weekly planner, daily logs, Kanban task board, portfolio, teacher-led rubric evaluation, analytics, and settings
- Slide-style main navigation with no sidebar dependency
- CSV, HTML, weekly plan, and database backup exports

## Learning Sequence

1. Canva basics
2. Color, typography, layout
3. Image editing in Photopea
4. AI image generation
5. Digital drawing in ibisPaint
6. Illustration workflow
7. Character design
8. Photoshop basics
9. Advanced AI style exploration
10. Portfolio building

## Folder Structure

```text
leila_creative_learning_studio/
  app.py
  requirements.txt
  .env.example
  README.md
  data/leila_learning.db
  assets/logo_placeholder.png
  assets/
  modules/
    database.py
    seed_data.py
    ai_coach.py
    evaluation.py
    portfolio.py
    ui_components.py
    learning_content.py
  exports/portfolio/
  exports/reports/
```

## Future Upgrades

- Add login for multiple students
- Add richer image preview annotation
- Add PDF portfolio export
- Add real Canva template links
- Add automatic visual analysis when a vision model is configured
