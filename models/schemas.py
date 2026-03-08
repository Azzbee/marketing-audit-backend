from pydantic import BaseModel, Field
from typing import Optional, List, Literal
from datetime import datetime


class CategoryScore(BaseModel):
    score: int = Field(ge=0, le=100)
    label: Literal["Strong", "Needs Work", "Critical"]
    reasoning: str


class PriorityFix(BaseModel):
    rank: int
    title: str
    problem: str
    solution: str
    impact: Literal["High", "Medium", "Low"]


class Finding(BaseModel):
    status: Literal["Good", "Weak", "Missing"]
    current: str
    analysis: str


class Rewrite(BaseModel):
    current: str
    suggested: str
    reasoning: str


class Scores(BaseModel):
    positioning: CategoryScore
    messaging: CategoryScore
    trustSignals: CategoryScore
    callToAction: CategoryScore
    contentClarity: CategoryScore


class Findings(BaseModel):
    whatYouSell: Finding
    whoItsFor: Finding
    whyYou: Finding
    proofElements: Finding
    ctaClarity: Finding


class Rewrites(BaseModel):
    headline: Rewrite
    subheadline: Rewrite
    cta: Rewrite


class AuditResult(BaseModel):
    overallScore: int = Field(ge=0, le=100)
    summary: str
    brandRoast: str
    scores: Scores
    priorityFixes: List[PriorityFix]
    findings: Findings
    rewrites: Rewrites


class ContentPillar(BaseModel):
    name: str
    description: str
    percentage: int


class DayPlan(BaseModel):
    day: int
    contentType: Literal["Carousel", "Single Image", "Reel", "Story", "Text Post", "Thread"]
    platform: Literal["Instagram", "LinkedIn", "Twitter", "TikTok"]
    pillar: str
    hook: str
    outline: List[str]
    cta: str
    caption: str
    hashtags: List[str]


class ContentPlan(BaseModel):
    positioning: str
    targetAudience: str
    pillars: List[ContentPillar]
    calendar: List[DayPlan]


class Audit(BaseModel):
    id: str
    url: str
    status: Literal["processing", "completed", "failed"]
    createdAt: str
    result: Optional[AuditResult] = None
    plan: Optional[ContentPlan] = None


class AuditRequest(BaseModel):
    url: str


class AuditResponse(BaseModel):
    audit_id: str
    status: str


class ScrapedData(BaseModel):
    url: str
    title: str
    metaDescription: str
    headings: dict
    paragraphs: List[str]
    ctaButtons: List[str]
    socialLinks: dict
    images: List[dict]
