import os
import asyncio
from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
from datetime import datetime
import uuid

load_dotenv()

from models.schemas import AuditRequest, AuditResponse, Audit
from services.scraper import scrape_website
from services.analyzer import analyze_website
from services.planner import generate_content_plan
from db.supabase import (
    create_audit,
    get_audit,
    update_audit_scraped_data,
    complete_audit,
    fail_audit
)
from sample_data import SAMPLE_AUDIT

app = FastAPI(title="Marketing Audit API", version="1.0.0")

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3033", "https://*.vercel.app"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# In-memory store for development (when Supabase is not configured)
in_memory_audits: dict = {}


def is_supabase_configured() -> bool:
    return bool(os.getenv("SUPABASE_URL") and os.getenv("SUPABASE_KEY"))


async def process_audit(audit_id: str, url: str):
    """Background task to process an audit."""
    try:
        # Step 1: Scrape the website
        scraped_data = await scrape_website(url)

        if is_supabase_configured():
            await update_audit_scraped_data(audit_id, scraped_data)
        else:
            in_memory_audits[audit_id]["scraped_data"] = scraped_data

        # Step 2: Analyze with Claude
        audit_result = await analyze_website(url, scraped_data)

        # Step 3: Generate content plan with Claude
        content_plan = await generate_content_plan(url, audit_result)

        # Step 4: Save results
        if is_supabase_configured():
            await complete_audit(audit_id, audit_result, content_plan)
        else:
            in_memory_audits[audit_id].update({
                "status": "completed",
                "audit_result": audit_result,
                "content_plan": content_plan
            })

    except Exception as e:
        print(f"Error processing audit {audit_id}: {e}")
        if is_supabase_configured():
            await fail_audit(audit_id)
        else:
            in_memory_audits[audit_id]["status"] = "failed"


@app.get("/")
async def root():
    return {"message": "Marketing Audit API", "status": "running"}


@app.post("/api/audit", response_model=AuditResponse)
async def create_new_audit(request: AuditRequest, background_tasks: BackgroundTasks):
    """Create a new audit and start processing in the background."""
    url = request.url.strip()

    # Basic URL validation
    if not url.startswith(("http://", "https://")):
        url = f"https://{url}"

    if is_supabase_configured():
        audit_record = await create_audit(url)
        audit_id = audit_record["id"]
    else:
        # Use in-memory store for development
        audit_id = str(uuid.uuid4())
        in_memory_audits[audit_id] = {
            "id": audit_id,
            "url": url,
            "status": "processing",
            "created_at": datetime.utcnow().isoformat(),
            "scraped_data": None,
            "audit_result": None,
            "content_plan": None
        }

    # Start background processing
    background_tasks.add_task(process_audit, audit_id, url)

    return AuditResponse(audit_id=audit_id, status="processing")


@app.get("/api/audit/{audit_id}")
async def get_audit_status(audit_id: str):
    """Get the status and results of an audit."""
    if is_supabase_configured():
        audit_record = await get_audit(audit_id)
        if not audit_record:
            raise HTTPException(status_code=404, detail="Audit not found")
    else:
        audit_record = in_memory_audits.get(audit_id)
        if not audit_record:
            raise HTTPException(status_code=404, detail="Audit not found")

    # Format response
    response = {
        "id": audit_record["id"],
        "url": audit_record["url"],
        "status": audit_record["status"],
        "createdAt": audit_record.get("created_at", audit_record.get("createdAt", "")),
    }

    if audit_record["status"] == "completed":
        response["result"] = audit_record.get("audit_result")
        response["plan"] = audit_record.get("content_plan")

    return response


@app.get("/api/audit/{audit_id}/pdf")
async def get_audit_pdf(audit_id: str):
    """Generate and return PDF download URL."""
    # For hackathon, we'll generate PDF client-side
    # This endpoint can be used for server-side PDF if needed
    if is_supabase_configured():
        audit_record = await get_audit(audit_id)
    else:
        audit_record = in_memory_audits.get(audit_id)

    if not audit_record:
        raise HTTPException(status_code=404, detail="Audit not found")

    if audit_record["status"] != "completed":
        raise HTTPException(status_code=400, detail="Audit not yet completed")

    # Return the audit data for client-side PDF generation
    return {
        "audit_id": audit_id,
        "ready": True,
        "message": "Use client-side PDF generation with this audit data"
    }


@app.get("/api/sample")
async def get_sample_audit():
    """Return a pre-generated sample audit for demo reliability."""
    return SAMPLE_AUDIT


@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "supabase_configured": is_supabase_configured(),
        "anthropic_configured": bool(os.getenv("ANTHROPIC_API_KEY"))
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8020)
