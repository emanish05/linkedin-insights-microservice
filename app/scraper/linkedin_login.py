from playwright.sync_api import sync_playwright
import time
import os

STATE_FILE = "linkedin_state.json"


def login_and_save():
    """
    ONE-TIME manual login.
    Saves LinkedIn session to linkedin_state.json
    """
    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=False,
            slow_mo=50
        )

        context = browser.new_context()
        page = context.new_page()

        print("🌐 Opening LinkedIn login page...")
        page.goto("https://www.linkedin.com/login", timeout=60000)

        print("🔐 LOG IN MANUALLY in the browser")
        print("⏳ Waiting until LinkedIn home page loads...")

        # Wait until login completes
        page.wait_for_url("**/feed/**", timeout=300000)

        print("✅ Login detected. Saving session...")
        context.storage_state(path=STATE_FILE)

        print(f"💾 Login state saved to {STATE_FILE}")
        print("⚠️ DO NOT close the browser for 5 seconds")

        time.sleep(5)
        browser.close()


def get_logged_in_page():
    """
    Reuses saved LinkedIn login session.
    Used by scraper every time.
    """
    if not os.path.exists(STATE_FILE):
        raise RuntimeError(
            "Login state not found. Run login_and_save() first."
        )

    p = sync_playwright().start()
    browser = p.chromium.launch(headless=False)

    context = browser.new_context(
        storage_state=STATE_FILE
    )

    page = context.new_page()
    return p, browser, page


if __name__ == "__main__":
    # Run this file directly ONLY for manual login
    login_and_save()
