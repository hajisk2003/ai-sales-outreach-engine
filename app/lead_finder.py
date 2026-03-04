from duckduckgo_search import DDGS


def find_leads(industry):

    leads = []

    query = f"{industry} companies"

    with DDGS() as ddgs:
        results = ddgs.text(query, max_results=5)

        for r in results:
            leads.append({
                "company": r["title"],
                "website": r["href"]
            })

    return leads