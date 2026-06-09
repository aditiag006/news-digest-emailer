import json
from fetch_news import fetch_news
def build_email(config):
    topics = config["topics"]
    title = config["digest_title"]
    sections_html = ""
    seen_urls = set()
    for topic in topics:
        articles = fetch_news(topic)
        cards_html = ""
        for a in articles:
            if a["url"] in seen_urls:
                continue
            seen_urls.add(a["url"])
            cards_html += f"""
            <div style="border-left:3px solid #4A90D9;padding:10px 14px;margin-bottom:12px;">
              <a href="{a['url']}" style="font-size:15px;color:#1a1a1a;font-weight:bold;">{a['title']}</a>
              <p style="font-size:13px;color:#555;margin:6px 0 4px;">{a['description'] or ''}</p>
              <p style="font-size:11px;color:#999;">{a['source']['name']}</p>
            </div>"""

        if cards_html:
            sections_html += f"<h2 style='font-size:18px;border-bottom:2px solid #eee;padding-bottom:6px;'>{topic.title()}</h2>{cards_html}"
    return f"<html><body style='font-family:Arial,sans-serif;max-width:600px;margin:auto;padding:20px;'><h1>{title}</h1>{sections_html}</body></html>"            