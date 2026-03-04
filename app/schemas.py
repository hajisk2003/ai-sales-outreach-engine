from pydantic import BaseModel

class LeadCreate(BaseModel):
    company_name: str
    website: str
    email: str
    industry: str