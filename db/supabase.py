import os
from supabase import create_client, Client
from typing import Optional
import json

supabase_url = os.getenv("SUPABASE_URL", "")
supabase_key = os.getenv("SUPABASE_KEY", "")

supabase: Optional[Client] = None

def get_supabase() -> Client:
    global supabase
    if supabase is None:
        if not supabase_url or not supabase_key:
            raise ValueError("SUPABASE_URL and SUPABASE_KEY must be set")
        supabase = create_client(supabase_url, supabase_key)
    return supabase


async def create_audit(url: str) -> dict:
    """Create a new audit record in the database."""
    client = get_supabase()
    result = client.table("audits").insert({
        "url": url,
        "status": "processing"
    }).execute()
    return result.data[0]


async def get_audit(audit_id: str) -> Optional[dict]:
    """Get an audit by ID."""
    client = get_supabase()
    result = client.table("audits").select("*").eq("id", audit_id).execute()
    if result.data:
        return result.data[0]
    return None


async def update_audit(audit_id: str, data: dict) -> dict:
    """Update an audit record."""
    client = get_supabase()
    result = client.table("audits").update(data).eq("id", audit_id).execute()
    return result.data[0]


async def update_audit_status(audit_id: str, status: str) -> dict:
    """Update just the status of an audit."""
    return await update_audit(audit_id, {"status": status})


async def update_audit_scraped_data(audit_id: str, scraped_data: dict) -> dict:
    """Update the scraped data for an audit."""
    return await update_audit(audit_id, {"scraped_data": scraped_data})


async def update_audit_result(audit_id: str, audit_result: dict) -> dict:
    """Update the audit result."""
    return await update_audit(audit_id, {"audit_result": audit_result})


async def update_audit_plan(audit_id: str, content_plan: dict) -> dict:
    """Update the content plan."""
    return await update_audit(audit_id, {"content_plan": content_plan})


async def complete_audit(audit_id: str, audit_result: dict, content_plan: dict) -> dict:
    """Mark audit as completed with results."""
    return await update_audit(audit_id, {
        "status": "completed",
        "audit_result": audit_result,
        "content_plan": content_plan
    })


async def fail_audit(audit_id: str) -> dict:
    """Mark audit as failed."""
    return await update_audit(audit_id, {"status": "failed"})
