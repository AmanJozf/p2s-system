from pydantic import BaseModel, Field, field_validator
from typing import List, Optional

class ProblemRequest(BaseModel):
    problem_description: str = Field(..., min_length=2, max_length=2000, description="The user's raw problem description in plain everyday language.")
    language: Optional[str] = Field("en", description="Target language ('en' or 'de')")

    @field_validator("problem_description")
    @classmethod
    def clean_problem_description(cls, v: str) -> str:
        cleaned = v.strip()
        if len(cleaned) < 2:
            raise ValueError("Problem description must contain at least 2 non-whitespace characters.")
        return cleaned

    @field_validator("language")
    @classmethod
    def normalize_language(cls, v: Optional[str]) -> str:
        val = (v or "en").strip().lower()
        return val if val in ("en", "de") else "en"

class ClarificationRequest(BaseModel):
    session_id: str = Field(..., min_length=1, max_length=100)
    original_problem: str = Field(..., min_length=1, max_length=2000)
    previous_question: str = Field(..., max_length=1000)
    user_answer: str = Field(..., min_length=1, max_length=2000)
    language: Optional[str] = Field("en", description="Target language ('en' or 'de')")

    @field_validator("original_problem", "user_answer")
    @classmethod
    def clean_non_empty(cls, v: str) -> str:
        cleaned = v.strip()
        if not cleaned:
            raise ValueError("Field cannot be empty or whitespace only.")
        return cleaned

    @field_validator("language")
    @classmethod
    def normalize_language(cls, v: Optional[str]) -> str:
        val = (v or "en").strip().lower()
        return val if val in ("en", "de") else "en"

class MatchedService(BaseModel):
    name: str
    role: str
    official_link: str
    is_free: bool
    phone: Optional[str] = None
    region: Optional[str] = "Berlin / Germany"
    relevance_score: Optional[int] = Field(default=95, description="Semantic match relevance percentage")

class TriageResponse(BaseModel):
    session_id: str
    status: str = Field(..., description="'resolved', 'needs_clarification', or 'emergency'")
    domain: str = Field(..., description="Categorized problem domain")
    urgency: Optional[str] = Field(default="Medium", description="Low, Medium, High, or CRITICAL_EMERGENCY")
    confidence_score: int = Field(default=94, description="Calculated semantic confidence match percentage")
    matching_method: str = Field(default="LLM intent classification + verified service lookup", description="Method used")
    provider: Optional[str] = Field(default=None, description="Which model/engine produced this answer")
    is_emergency: bool = Field(default=False, description="True if immediate life safety / physical danger hazard")
    emergency_notice: Optional[str] = Field(None, description="Clear emergency instruction (e.g. dial 112 / evacuate)")
    specific_issue: Optional[str] = Field(default="Citizen Support Request", description="Concise professional summary of the diagnosed issue")
    follow_up_question: Optional[str] = Field(None, description="A single targeted question if clarification is needed")
    suggested_options: Optional[List[str]] = Field(default=[], description="Quick multiple-choice options for the user")
    action_checklist: Optional[List[str]] = Field(default=[], description="Step-by-step resolution plan")
    recommended_services: Optional[List[MatchedService]] = Field(default=[], description="Verified real-world services")
