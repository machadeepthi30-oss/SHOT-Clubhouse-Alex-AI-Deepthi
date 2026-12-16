"""Standalone Workstream 3 copy preview using synthetic API responses.

Run: python alex_demo_copy.py
The shared API handles authentication and authorisation before returning data.
"""

from urllib.parse import urlsplit


def coach_recap(outcome, updates=()):
    if outcome != "ok":
        return "I couldn’t load this week’s updates. Please try again.", []
    if not updates:
        return "You’re up to date. There are no new posts for your team this week.", []

    items = []
    for update in updates:
        url = update.get("post_url") or ""
        parsed = urlsplit(url)
        usable = ((parsed.scheme == "https" and bool(parsed.hostname))
                  or (not parsed.scheme and not parsed.netloc and url.startswith("/")
                      and not url.startswith("//") and "\\" not in url))
        items.append({
            "summary": update["summary"],
            "link_text": "View original post" if usable else "Original post link unavailable",
            "url": url if usable else None,
        })
    return "What changed this week", items


def parent_rsvp(outcome, record=None):
    if outcome == "forbidden":
        return "You can only view RSVP details for your own child."
    if outcome not in ("ok", "no_response") or not record:
        return "I couldn’t load the RSVP. Please try again."
    status = "No response yet." if outcome == "no_response" else record["status"]
    return f"{record['child']}’s RSVP for {record['event']}\n{record['date']} · {status}"


def main():
    # The .example URL is a test fixture. The shared app supplies real post destinations.
    post_url = "https://club.example/posts/training-update"
    update = {"summary": "Saturday training now starts at 10:30 am.", "post_url": post_url}
    title, items = coach_recap("ok", [update])
    assert items[0]["url"] == post_url
    assert coach_recap("ok")[1] == []
    assert coach_recap("ok", [{"summary": "Update"}])[1][0]["url"] is None
    assert coach_recap("ok", [{"summary": "Update", "post_url": "javascript:alert(1)"}])[1][0]["url"] is None
    assert coach_recap("error")[1] == []

    record = {"child": "Maya", "event": "Saturday training",
              "date": "Saturday 19 December", "status": "Going"}
    allowed = parent_rsvp("ok", record)
    refused = parent_rsvp("forbidden", record)
    assert allowed.endswith("Going")
    assert "No response yet." in parent_rsvp("no_response", record)
    assert refused == "You can only view RSVP details for your own child."
    assert parent_rsvp("error") == "I couldn’t load the RSVP. Please try again."

    print(f"{title}\n{items[0]['summary']}\n{items[0]['link_text']} (example): {items[0]['url']}")
    print(f"\n{coach_recap('ok')[0]}\n\n{allowed}\n\n{refused}")
    print("\nAll standalone demo checks passed.")


if __name__ == "__main__":
    main()
