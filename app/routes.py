from fastapi import APIRouter, Query
from app.services.page_service import get_page_by_slug, list_pages

router = APIRouter()


@router.get("/pages/{page_slug}")
def get_page(page_slug: str):
    return get_page_by_slug(page_slug)


@router.get("/pages")
def get_pages(
    industry: str | None = None,
    name: str | None = None,
    min_followers: int | None = Query(None, ge=0),
    max_followers: int | None = Query(None, ge=0),
    limit: int = Query(10, ge=1, le=100),
    offset: int = Query(0, ge=0),
):
    return list_pages(
        industry=industry,
        name=name,
        min_followers=min_followers,
        max_followers=max_followers,
        limit=limit,
        offset=offset,
    )
