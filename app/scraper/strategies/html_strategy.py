import re


def parse_followers(text: str):
    text = text.lower()
    match = re.search(r"([\d.,]+)\s*([km]?)", text)
    if not match:
        return None

    number, suffix = match.groups()
    number = float(number.replace(",", ""))

    if suffix == "k":
        number *= 1_000
    elif suffix == "m":
        number *= 1_000_000

    return int(number)


def parse_headcount(text: str):
    """
    Examples:
    '10,001+ employees' -> 10001
    '1-10 employees' -> 1
    """
    text = text.lower()
    numbers = re.findall(r"\d+", text.replace(",", ""))
    return int(numbers[0]) if numbers else None


def try_html_strategy(page):
    data = {
        "name": None,
        "followers_count": None,
        "description": None,
        "website": None,
        "profile_picture": None,
        "industry": None,
        "head_count": None,
        "specialities": None,
    }

    # ✅ Company Name
    try:
        data["name"] = page.locator("h1").first.inner_text().strip()
    except:
        pass

    # ✅ Followers Count
    try:
        spans = page.locator("span").all_inner_texts()
        for text in spans:
            if "followers" in text.lower():
                data["followers_count"] = parse_followers(text)
                break
    except:
        pass

    # ✅ Description (robust & generic)
    try:
        paragraphs = page.locator("main p")
        for i in range(min(paragraphs.count(), 6)):
            text = paragraphs.nth(i).inner_text().strip()
            if len(text) < 60:
                continue
            if any(x in text.lower() for x in ["followers", "employees", "linkedin"]):
                continue

            data["description"] = " ".join(text.split())
            break
    except:
        pass

    # ✅ Website
    try:
        links = page.locator("a").all()
        for link in links:
            href = link.get_attribute("href")
            if href and "http" in href and "linkedin.com" not in href:
                data["website"] = href
                break
    except:
        pass

    # ✅ Profile Picture (company logo)
    try:
        img = page.locator("img[alt*='logo']").first
        src = img.get_attribute("src")
        if src:
            data["profile_picture"] = src
    except:
        pass

    # ✅ ABOUT PAGE DATA (Industry / Headcount / Specialities)
    try:
        labels = page.locator("dt")
        values = page.locator("dd")

        for i in range(labels.count()):
            label = labels.nth(i).inner_text().strip().lower()
            value = values.nth(i).inner_text().strip()

            if "industry" in label:
                data["industry"] = value

            elif "company size" in label:
                data["head_count"] = parse_headcount(value)

            elif "specialties" in label:
                data["specialities"] = value
    except:
        pass

    return data
