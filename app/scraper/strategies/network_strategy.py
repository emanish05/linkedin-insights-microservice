def try_network(page):
    data = {}

    def handle_response(resp):
        if "graphql" in resp.url:
            try:
                json = resp.json()
                data.update(json)
            except:
                pass

    page.on("response", handle_response)
    page.wait_for_timeout(5000)

    return data if data else None
