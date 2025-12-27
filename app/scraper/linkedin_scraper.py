from app.scraper.linkedin_login import get_logged_in_page
from app.scraper.strategies.html_strategy import try_html_strategy


def scrape_linkedin_page(slug: str):
    print(f"🚀 Starting scrape for: {slug}")

    p, browser, page = get_logged_in_page()

    try:
        base_url = f"https://www.linkedin.com/company/{slug}/"

        # 1️⃣ Visit COMPANY HOME PAGE
        page.goto(base_url, timeout=60000)
        page.wait_for_timeout(4000)

        data = try_html_strategy(page)

        # 2️⃣ Visit ABOUT PAGE (IMPORTANT)
        about_url = f"{base_url}about/"
        page.goto(about_url, timeout=60000)
        page.wait_for_timeout(4000)

        about_data = try_html_strategy(page)

        # 3️⃣ Merge ABOUT data safely
        for key in ["industry", "head_count", "specialities"]:
            if about_data.get(key):
                data[key] = about_data[key]

        data["page_slug"] = slug
        data["url"] = base_url

        return data

    finally:
        browser.close()
        p.stop()
