from sqlalchemy.orm import Session
from sqlalchemy import desc
from app.database import SessionLocal
from app.models import Page
from app.scraper.linkedin_scraper import scrape_linkedin_page


def get_page_by_slug(page_slug: str):
    """
    DB-FIRST + SAFE RETRY LOGIC
    """

    db: Session = SessionLocal()

    try:
        # 1️⃣ Check DB
        page = db.query(Page).filter(Page.page_slug == page_slug).first()

        if page:
            # If already scraped successfully or partially, return DB
            if page.scrape_status in ("SUCCESS", "PARTIAL"):
                print(f"✅ Found in DB: {page_slug}")
                return page

            # Retry only if failed or blocked
            print(f"🔁 Retrying scrape for: {page_slug}")

        else:
            print(f"🕷️ Not in DB, scraping: {page_slug}")

        # 2️⃣ Scrape LinkedIn
        scraped_data = scrape_linkedin_page(page_slug)

        if not scraped_data or not scraped_data.get("name"):
            scrape_status = "FAILED"
        else:
            # Determine PARTIAL vs SUCCESS
            important_fields = ["industry", "head_count", "specialities", "website"]
            missing = [f for f in important_fields if not scraped_data.get(f)]
            scrape_status = "PARTIAL" if missing else "SUCCESS"

        # 3️⃣ Insert or Update
        if not page:
            page = Page(page_slug=page_slug)
            db.add(page)

        page.name = scraped_data.get("name")
        page.url = scraped_data.get("url")
        page.profile_picture = scraped_data.get("profile_picture")
        page.description = scraped_data.get("description")
        page.website = scraped_data.get("website")
        page.industry = scraped_data.get("industry")
        page.followers_count = scraped_data.get("followers_count")
        page.head_count = scraped_data.get("head_count")
        page.specialities = scraped_data.get("specialities")
        page.scrape_status = scrape_status

        db.commit()
        db.refresh(page)

        print(f"💾 Stored in DB ({scrape_status}): {page_slug}")
        return page

    except Exception as e:
        db.rollback()
        print(f"❌ Scraping error for {page_slug}: {e}")
        raise e

    finally:
        db.close()


# ================================
# ✅ STAGE 2 — DB-ONLY LIST API
# ================================

def list_pages(
    industry: str | None = None,
    name: str | None = None,
    min_followers: int | None = None,
    max_followers: int | None = None,
    limit: int = 10,
    offset: int = 0,
):
    """
    DB-only pagination + filtering
    NO scraping
    """

    db: Session = SessionLocal()

    try:
        query = db.query(Page)

        # 🔍 Filters
        if industry:
            query = query.filter(Page.industry == industry)

        if name:
            query = query.filter(Page.name.ilike(f"%{name}%"))

        if min_followers is not None:
            query = query.filter(Page.followers_count >= min_followers)

        if max_followers is not None:
            query = query.filter(Page.followers_count <= max_followers)

        # 🔢 Total count BEFORE pagination
        total = query.count()

        # 📄 Paginated items
        items = (
            query
            .order_by(desc(Page.followers_count))  # stable ordering
            .limit(limit)
            .offset(offset)
            .all()
        )

        return {
            "total": total,
            "limit": limit,
            "offset": offset,
            "items": items
        }

    finally:
        db.close()