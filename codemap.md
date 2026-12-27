# Repository Atlas: OFM — Alina Prompt Studio

Prompt-production workspace for Alina Sky alt-girl aesthetic shoots. No media generation. Builds structured text prompts (socials + fanplace destinations) via WaveSpeed-free backend. Web UI control panel at `localhost:8000`. No build step, zero npm, pure vanilla.

## System Entry Points
- `webui/server.py`: HTTP server (port 8000) — serves UI + REST API
- `scripts/open_server.py`: Launcher — starts server subprocess
- `pipeline/prompt_bank.py`: Prompt composition (`build_jobs_multi`) — active, no media generation

## Directory Map
| Directory | Responsibility | Status |
|-----------|---------------|--------|
| `core/` | Shared config, errors, day-path, text generator | Active |
| `api/` | RETIRED — WaveSpeed REST client moved to UNUSED FILES | Retired |
| `webui/` | Web control panel — HTTP server, REST API, activity log | Active |
| `webui/static/` | Frontend — HTML/CSS/JS (6 modules) | Active |
| `pipeline/` | Prompt bank (composition only) | Active |
| `scripts/` | Utility entry points (server launcher, caption generator) | Partial (some retired) |
| `UNUSED FILES/` | Git-ignored archive of retired assets | Archive |
| `docs/` | Style guides + identity reference + changelog | Active |

## Configuration
- `core/settings.json` — identity settings only
- `docs/wavespeed_identity_alina.md` — legacy identity file (name, avatar URL, API key), local ref only

## Key Dependencies
- None external (stdlib backend, vanilla JS frontend). WaveSpeed AI REST API removed.

## Active API Endpoints (`webui/server.py`)
- `GET /` — serve index.html (reloads per request)
- `GET /static/*` — static assets
- `POST /api/prompts/generate` — structured prompt jobs (destination, vibe, camera, lighting, time, outfit top/bottom, count)
- `GET /api/ping` — health
- `GET /api/activity` — run history
- `GET /api/presets` — list presets
- `GET/POST /api/settings/identity` — identity (local-only avatar)
- `POST /api/settings/identity/upload` — local image upload (max 5MB)
- `GET/POST /api/caption-banks/*` — caption banks (deferred)

## Removed Endpoints
`/api/run/photo`, `/api/outputs`, `/api/progress`, `/api/balance*`, `/api/wavespeed/*`, `/api/settings/key/status`, `/api/settings/wavespeed/*`, `/api/settings/banks/*`, `/api/media/delete`, `/api/captions/generate`, `/api/dashboard/refresh`

## Frontend JS Modules (`webui/static/js/`)
`core.js`, `theme.js`, `layout.js`, `captions.js`, `generation.js`, `init.js` (6 modules; `settings.js`, `promptBanks.js`, `bankEditor.js`, `outputs.js`, `apiProviders.js` deleted). `init.js` owns single `DOMContentLoaded` entry point.

## Prompt Banks (`pipeline/prompt_bank.py`)
Two hardcoded banks: `SOCIALS_BANK` (socials reference content) and `FANPLACE_BANK` (independent fanplace content: separate scenes, framing, poses, handheld poses; shared lighting, hair, quality, negatives, identity). `build_jobs_multi(count, vibe, top_category, bottom_category, camera_style, lighting, time_of_day, destination)` selects the bank by `destination` (socials → `SOCIALS_BANK`, fanplace → `FANPLACE_BANK`). → jobs with 10 sections: identity, shoot_intent, outfit, pose_expression, environment, camera_framing, lighting, realism, continuity, negative_instructions. Destinations: socials (natural + variation), fanplace (seductive poses, varied framing, set continuity).
