# Marketing Audit Backend

A FastAPI service that scrapes a website, sends the extracted content to Anthropic Claude for analysis, and returns a structured marketing audit plus a 30-day social content plan. Results are persisted to Supabase when configured, or held in memory during local development.

---

## What it does

When a request comes in to create an audit, the API immediately returns an audit ID with status `processing` and queues a background task. That background task runs three steps in sequence:

1. Calls an external scraping service (or falls back to generated mock data) to extract the page's title, meta description, headings, body text, CTA buttons, social links, and image metadata.
2. Sends the scraped content to Claude with a detailed system prompt instructing it to act as a senior marketing strategist and return a structured JSON audit.
3. Sends the audit result back to Claude with a second system prompt to generate a 30-day content calendar tailored to the brand's specific weaknesses.

The frontend polls `GET /api/audit/{id}` every two seconds. Once the background task completes and the status is updated to `completed`, the full result and plan are returned in that same endpoint response.

---

## API endpoints

### `POST /api/audit`

Creates a new audit and starts background processing.

Request body:
```json
{ "url": "https://example.com" }
```

Response:
```json
{ "audit_id": "uuid-string", "status": "processing" }
```

If the URL is missing the `https://` or `http://` prefix, the backend prepends `https://` automatically.

---

### `GET /api/audit/{audit_id}`

Returns the current status and, when completed, the full results.

While processing:
```json
{ "id": "...", "url": "...", "status": "processing", "createdAt": "..." }
```

When completed:
```json
{
  "id": "...",
  "url": "...",
  "status": "completed",
  "createdAt": "...",
  "result": { ... },
  "plan": { ... }
}
```

When failed:
```json
{ "id": "...", "url": "...", "status": "failed", "createdAt": "..." }
```

Returns HTTP 404 if the audit ID does not exist.

---

### `GET /api/audit/{audit_id}/pdf`

Confirms the audit is completed and ready for PDF generation. PDF generation itself is handled entirely client-side by the frontend using jsPDF. This endpoint returns:

```json
{ "audit_id": "...", "ready": true, "message": "Use client-side PDF generation with this audit data" }
```

Returns HTTP 400 if the audit has not yet completed.

---

### `GET /api/sample`

Returns a pre-generated audit for a fictional SaaS company called FlowMetrics (`sample_data.py`). This endpoint exists for demo reliability — the frontend uses it when the audit ID starts with `sample-`, bypassing all scraping and Claude calls. The sample includes a complete audit result with an overall score of 58 and a full 30-day content calendar.

---

### `GET /health`

Returns the service status and which external dependencies are configured:

```json
{ "status": "healthy", "supabase_configured": true, "anthropic_configured": true }
```

---

### `GET /`

Basic liveness check:
```json
{ "message": "Marketing Audit API", "status": "running" }
```

---

## How the Claude integration works

Claude is called twice per audit, handled by two separate service modules.

### First call — audit analysis (`services/analyzer.py`)

Model: `claude-sonnet-4-20250514`
Max tokens: 4096

The system prompt (`prompts/audit_prompt.py`) instructs Claude to behave as a ruthlessly specific marketing strategist who references exact copy from the site, quantifies impact where possible, and never gives generic advice. The prompt explicitly forbids hedging phrases like "consider improving" and requires concrete rewrites that are copy-paste ready.

The user prompt passes the website URL and the full scraped data as a JSON block, then asks Claude to return a single JSON object matching a specific schema. The schema covers:

- `overallScore` — integer 0-100
- `summary` — 2-3 sentence executive summary
- `brandRoast` — one memorable, blunt sentence naming the biggest problem
- `scores` — five category objects, each with a `score` (0-100), a `label` (Strong/Needs Work/Critical), and a `reasoning` string that references actual content from the page
- `priorityFixes` — five ranked objects with `title`, `problem`, `solution`, and `impact` (High/Medium/Low)
- `findings` — five objects (whatYouSell, whoItsFor, whyYou, proofElements, ctaClarity) each with `status` (Good/Weak/Missing), the `current` text found on the page, and an `analysis`
- `rewrites` — three objects (headline, subheadline, cta) each with `current`, `suggested`, and `reasoning`

The response text is parsed as JSON. If Claude wraps the output in a markdown code fence, the parser strips it before parsing.

### Second call — content plan (`services/planner.py`)

Model: `claude-sonnet-4-20250514`
Max tokens: 8192

The system prompt (`prompts/plan_prompt.py`) instructs Claude to produce hyper-specific content plans with scroll-stopping hooks and complete, ready-to-post captions rather than vague directions. The prompt includes a concrete bad/good example showing the expected level of specificity.

The user prompt passes the audit summary, the brand roast, the positioning score, and the top three priority fixes as context. Claude returns a JSON object with:

- `positioning` — 1-2 sentence positioning statement for content
- `targetAudience` — specific audience description
- `pillars` — array of content pillars with name, description, and percentage (totaling 100)
- `calendar` — array of 30 `DayPlan` objects, each specifying `day`, `contentType` (Carousel/Single Image/Reel/Story/Text Post/Thread), `platform` (Instagram/LinkedIn/Twitter/TikTok), `pillar`, `hook`, `outline`, `cta`, `caption`, and `hashtags`

The prompt instructs Claude to mix platforms, vary content types across the month, write captions that are complete and ready to post, and build a narrative arc across all 30 days.

---

## What the scraper collects

The scraper (`services/scraper.py`) calls an external scraping microservice at `SCRAPING_SERVICE_URL` via an HTTP POST to `/scrape`. If that service is unavailable or returns an error, it falls back to a mock data generator that constructs realistic-looking scraped data from the domain name alone.

The data structure collected from a real page (or simulated by the mock):

```
url              The full URL
title            Page <title> tag content
metaDescription  <meta name="description"> content
headings         Dict with keys h1, h2 containing lists of heading text
paragraphs       List of body paragraph strings
ctaButtons       List of button and CTA link text found on the page
socialLinks      Dict with keys twitter, linkedin, instagram containing URLs
images           List of dicts with src and alt for each image
```

This data is stored on the audit record in Supabase (or in memory) as `scraped_data` before the Claude analysis begins.

---

## Data persistence

The backend detects at startup whether `SUPABASE_URL` and `SUPABASE_KEY` are set. If both are present, all audit records are read from and written to a Supabase `audits` table via the official Python client. The table stores `url`, `status`, `scraped_data` (JSON), `audit_result` (JSON), and `content_plan` (JSON).

If Supabase is not configured, the backend uses a module-level Python dict (`in_memory_audits`) as a simple key-value store. This means all audit data is lost when the process restarts, but the API behaves identically for local development.

The Supabase helpers in `db/supabase.py` expose individual functions for each update operation: `create_audit`, `get_audit`, `update_audit_scraped_data`, `complete_audit`, and `fail_audit`. All write operations use a single underlying `update_audit` function.

---

## Data models (`models/schemas.py`)

All request and response shapes are defined as Pydantic v2 models:

| Model | Description |
|---|---|
| `AuditRequest` | Inbound: `url` string |
| `AuditResponse` | Outbound from POST: `audit_id`, `status` |
| `Audit` | Full audit record with optional `result` and `plan` |
| `AuditResult` | Complete analysis: score, roast, category scores, fixes, findings, rewrites |
| `CategoryScore` | `score` (0-100), `label` (Strong/Needs Work/Critical), `reasoning` |
| `PriorityFix` | `rank`, `title`, `problem`, `solution`, `impact` |
| `Finding` | `status` (Good/Weak/Missing), `current`, `analysis` |
| `Rewrite` | `current`, `suggested`, `reasoning` |
| `Scores` | Container for five `CategoryScore` fields |
| `Findings` | Container for five `Finding` fields |
| `Rewrites` | Container for three `Rewrite` fields |
| `ContentPlan` | `positioning`, `targetAudience`, `pillars`, `calendar` |
| `ContentPillar` | `name`, `description`, `percentage` |
| `DayPlan` | Full 30-day calendar entry with hook, outline, caption, hashtags |
| `ScrapedData` | Shape of data extracted from the target website |

---

## Tech stack

Verified from `requirements.txt` and source files:

| Package | Version | Role |
|---|---|---|
| FastAPI | 0.109.0 | Web framework and routing |
| Uvicorn | 0.27.0 | ASGI server |
| Anthropic | >= 0.40.0 | Claude API client |
| Supabase | 2.3.4 | Database client |
| Pydantic | 2.5.3 | Data validation and serialization |
| HTTPX | >= 0.27.0 | Async HTTP client for scraping service calls |
| python-dotenv | 1.0.0 | Environment variable loading |
| python-multipart | 0.0.6 | Form data parsing |

Python 3.11 is used in the project (confirmed by compiled `__pycache__` filenames).

---

## Project structure

```
main.py                    FastAPI app, CORS config, all route definitions, background task runner

models/
  schemas.py               Pydantic v2 models for all data shapes

services/
  scraper.py               Calls external scraping service, falls back to mock data generator
  analyzer.py              First Claude call — produces the marketing audit JSON
  planner.py               Second Claude call — produces the 30-day content plan JSON

prompts/
  audit_prompt.py          System and user prompts for the audit analysis call
  plan_prompt.py           System and user prompts for the content plan call

db/
  supabase.py              Supabase client initialization and all table operation helpers

sample_data.py             Pre-generated FlowMetrics audit used by the /api/sample endpoint
```

---

## Environment variables

Copy `.env.example` to `.env` and fill in the values:

```
ANTHROPIC_API_KEY=sk-ant-...         Required. Your Anthropic API key.
SUPABASE_URL=https://xxx.supabase.co  Optional. Enables persistent storage.
SUPABASE_KEY=eyJ...                   Optional. Required if SUPABASE_URL is set.
SCRAPING_SERVICE_URL=http://localhost:3001  Optional. URL of the scraping microservice.
                                           Falls back to mock data if not set or unreachable.
```

The only strictly required variable for a working audit is `ANTHROPIC_API_KEY`. Without Supabase, audits are stored in memory. Without a scraping service, mock data is used for analysis (results will still be generated, but will not reflect the actual website content).

---

## How to run

Prerequisites: Python 3.11 or later.

```bash
# Create and activate a virtual environment
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Copy and fill in environment variables
cp .env.example .env

# Start the development server
python main.py
```

The server starts on `0.0.0.0:8020`. The frontend's `.env.local` should point `NEXT_PUBLIC_API_URL` to `http://localhost:8020`.

To run with Uvicorn directly:

```bash
uvicorn main:app --host 0.0.0.0 --port 8020 --reload
```

The `--reload` flag restarts the server automatically on file changes during development.

### CORS

The backend allows requests from `http://localhost:3033` and `https://*.vercel.app`. If you run the frontend dev server on a different port, add it to the `allow_origins` list in `main.py`.
