import os
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
# def generate_email(company, industry, research):

#     prompt = f"""
#     Write a short personalized cold email.

#     Company: {company}
#     Industry: {industry}

#     Research:
#     {research}

#     Offer AI automation services.
#     Keep it professional and friendly.
#     """

#     response = client.chat.completions.create(
#         model="gpt-4o-mini",
#         messages=[
#             {"role": "user", "content": prompt}
#         ]
#     )

#     return response.choices[0].message.content

def generate_email(company, industry, research):

    email = f"""
Hi {company} Team,

I recently came across your work in the {industry} space and was impressed by the solutions you are building.

Based on a quick analysis, I noticed there may be opportunities to improve operational efficiency using AI automation — particularly in areas like customer engagement and lead qualification.

I would love to briefly connect and share how similar companies are using AI-driven workflows to streamline processes and improve conversion rates.

Would you be open to a quick conversation this week?

Best regards,
AI Automation Solutions
"""

    return email