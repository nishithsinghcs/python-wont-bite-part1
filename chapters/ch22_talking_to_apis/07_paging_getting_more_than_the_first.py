# Python Won't Bite, Part 1
# Chapter 22: Talking to APIs
# 8. Paging: Getting More Than the First Hundred

def fetch_all(fetch_page, max_pages=50):
    """Collect rows across pages until one comes back empty."""
    all_rows = []
    page = 1

    while page <= max_pages:
        batch = fetch_page(page)
        if not batch:
            break
        all_rows.extend(batch)
        page += 1

    return all_rows


# a stand-in for the real API, so this runs offline
PAGES = {1: [{"id": 1}, {"id": 2}], 2: [{"id": 3}], 3: []}

rows = fetch_all(lambda p: PAGES.get(p, []))
print("collected:", len(rows), "rows over", 3, "requests")


# Expected output:
#   collected: 3 rows over 3 requests
