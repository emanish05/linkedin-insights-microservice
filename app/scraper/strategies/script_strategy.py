def try_script(page):
    try:
        return page.evaluate("window.__INITIAL_STATE__")
    except:
        return None
