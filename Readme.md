# AI Investment Banking Platform

A two-part application for uploading financial PDFs, extracting investment banking content, and querying the document store using a multi-agent backend.

## Project structure

- `src/` — Next.js frontend application
  - `src/app/` — app router pages and layout
  - `src/hooks/` — React Query hooks for upload, query, and memory
  - `src/services/` — Axios-based API client
  - `src/lib/` — utility helpers and React Query provider
  - `src/types/` — shared frontend type definitions
- `backend/` — FastAPI backend service
  - `backend/routes/` — API routes for `/upload`, `/query`, and `/memory`
  - `backend/services/` — PDF ingestion, chunking, embedding, and vector storage
  - `memory/` — memory storage and FAISS index management
  - `graph/` — multi-agent workflow orchestration

## Prerequisites

- Node.js 20+ installed
- Python 3.11+ installed
- `npm` available
- Python packages installed from `requirements.txt`

## Backend setup

1. Create and activate a Python virtual environment (recommended):

```bash
python -m venv .venv
source .venv/Scripts/activate    # Windows
source .venv/bin/activate        # macOS/Linux
```

2. Install backend dependencies:

```bash
pip install -r requirements.txt
```

3. Start the FastAPI backend:

```bash
uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
```

4. Verify the backend is running by opening:

```text
http://localhost:8000/
```

## Frontend setup

1. Install frontend dependencies from the project root:

```bash
npm install
```

2. Start the Next.js development server from the root folder:

```bash
npm run dev
```

3. Open the app in the browser:

```text
http://localhost:3000
```

## Environment configuration

The frontend uses a rewrite rule in `next.config.ts` to proxy `/api/*` to the backend.

- If the backend is running locally on port `8000`, no extra configuration is required.
- To use a custom backend URL, set `NEXT_PUBLIC_API_URL` before starting the frontend.

Example:

```bash
set NEXT_PUBLIC_API_URL=http://localhost:8000
npm run dev
```

## How to use

- Upload a PDF file via the home page upload control.
- Enter an investment banking query in the text box.
- Click `Analyze` to send the query to the backend.
- Review returned documents, memory entries, and agent reports in the dashboard.

## Notes

- Uploaded documents are stored under `backend/data/uploads`.
- Vector data and memory state are persisted locally using FAISS and the `memory/` folder.
- The backend currently supports PDF ingestion, document retrieval, memory search, and multi-agent query processing.
