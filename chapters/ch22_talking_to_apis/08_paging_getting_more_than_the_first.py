# Python Won't Bite, Part 1
# Chapter 22: Talking to APIs
# 8. Paging: Getting More Than the First Hundred

def fetch_all(fetch_page, max_pages=50):
    """Collect rows across pages, and say so if the ceiling is reached."""
    all_rows = []
    page = 1

    while page <= max_pages:
        batch = fetch_page(page)
        if not batch:
            break
        all_rows.extend(batch)
        page += 1

    if page > max_pages:
        print(f"Warning: stopped at the {max_pages}-page limit. "
              f"There may be more data.")

    return all_rows
