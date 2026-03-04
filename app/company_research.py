import os
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
# def research_company(company, website, industry):

#     prompt = f"""
#     Research the company below and summarize their business.

#     Company: {company}
#     Website: {website}
#     Industry: {industry}

#     Provide:
#     - what they do
#     - potential automation opportunities
#     """

#     response = client.chat.completions.create(
#         model="gpt-4o-mini",
#         messages=[
#             {"role": "user", "content": prompt}
#         ]
#     )

#     return response.choices[0].message.content
def research_company(company, website, industry):

    research = f"""
    {company} operates in the {industry} industry.

    They likely provide services related to {industry} solutions.
    Potential automation opportunities include:
    - AI customer support
    - automated lead qualification
    - marketing automation
    """

    return research