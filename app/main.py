from fastapi import FastAPI, Request, Form
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from .lead_finder import find_leads
from .company_research import research_company
from .email_generator import generate_email
from .email_sender import send_email

app = FastAPI(title="AI Sales Automation Engine")

templates = Jinja2Templates(directory="templates")


@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


@app.post("/generate", response_class=HTMLResponse)
def generate(
    request: Request,
    company: str = Form(...),
    website: str = Form(...),
    industry: str = Form(...),
    email: str = Form(...)
):

    research = research_company(company, website, industry)

    generated_email = generate_email(company, industry, research)

    send_email(email, "AI Automation Opportunity", generated_email)

    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "research": research,
            "generated_email": generated_email,
        },
    )
    
    
@app.post("/find-leads", response_class=HTMLResponse)
def find_leads_route(request: Request, industry: str = Form(...)):

    leads = find_leads(industry)

    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "leads": leads
        },
    )