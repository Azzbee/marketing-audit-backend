import os
import httpx
from typing import Optional

SCRAPING_SERVICE_URL = os.getenv("SCRAPING_SERVICE_URL", "http://localhost:3001")


async def scrape_website(url: str) -> dict:
    """
    Call the scraping service to get website data.
    Falls back to mock data if service is unavailable.
    """
    try:
        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.post(
                f"{SCRAPING_SERVICE_URL}/scrape",
                json={"url": url}
            )
            if response.status_code == 200:
                data = response.json()
                if data.get("success"):
                    return data["data"]
    except Exception as e:
        print(f"Scraping service error: {e}")

    # Fall back to mock data for development
    return get_mock_scraped_data(url)


def get_mock_scraped_data(url: str) -> dict:
    """
    Generate realistic mock scraped data for development.
    This simulates what the scraping service would return.
    """
    # Extract domain for somewhat realistic mock data
    domain = url.replace("https://", "").replace("http://", "").split("/")[0]
    company_name = domain.split(".")[0].title()

    return {
        "url": url,
        "title": f"{company_name} - Modern Solutions for Growing Teams",
        "metaDescription": f"{company_name} helps teams work smarter with powerful analytics and insights. Start your free trial today.",
        "headings": {
            "h1": [f"Welcome to {company_name}"],
            "h2": [
                "Why Choose Us",
                "Our Features",
                "What Customers Say",
                "Pricing Plans",
                "Get Started Today"
            ]
        },
        "paragraphs": [
            f"{company_name} is the all-in-one platform for modern teams.",
            "We help you track, analyze, and optimize your workflow.",
            "Trusted by thousands of companies worldwide.",
            "Our intuitive dashboard gives you insights at a glance.",
            "Start your 14-day free trial. No credit card required.",
            "Join over 10,000 happy customers who have transformed their business.",
            "Our AI-powered analytics help you make data-driven decisions.",
            "Seamless integrations with your favorite tools."
        ],
        "ctaButtons": [
            "Get Started",
            "Start Free Trial",
            "Learn More",
            "Book a Demo",
            "Contact Sales"
        ],
        "socialLinks": {
            "twitter": f"https://twitter.com/{company_name.lower()}",
            "linkedin": f"https://linkedin.com/company/{company_name.lower()}",
            "instagram": ""
        },
        "images": [
            {"src": "/hero-image.png", "alt": "Dashboard screenshot"},
            {"src": "/feature-1.png", "alt": "Analytics feature"},
            {"src": "/team.jpg", "alt": "Our team"}
        ]
    }
