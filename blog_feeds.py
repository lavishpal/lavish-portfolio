"""Static discovery metadata for the published journal."""
from datetime import datetime, time, timezone
from email.utils import format_datetime
from html import escape
from urllib.parse import urljoin
from xml.etree import ElementTree as ET

from blog import SITE


def article_head(post):
    image = urljoin(SITE, post.cover or "/assets/journal-cover.png")
    canonical = SITE + post.url
    lines = [f'<link rel="canonical" href="{canonical}">']
    for name, value in {
        "og:type": "article", "og:title": post.title, "og:description": post.description,
        "og:url": canonical, "og:image": image, "article:published_time": post.date.isoformat(),
        "article:modified_time": (post.updated or post.date).isoformat(),
    }.items():
        lines.append(f'<meta property="{name}" content="{escape(value)}">')
    for name, value in {"twitter:card": "summary_large_image", "twitter:title": post.title,
                        "twitter:description": post.description, "twitter:image": image}.items():
        lines.append(f'<meta name="{name}" content="{escape(value)}">')
    if post.draft:
        lines.append('<meta name="robots" content="noindex,nofollow">')
    return "\n".join(lines)


def write_feeds(output, pages, posts, preview):
    sitemap = ET.Element("urlset", xmlns="http://www.sitemaps.org/schemas/sitemap/0.9")
    channel_root = ET.Element("rss", version="2.0")
    channel = ET.SubElement(channel_root, "channel")
    for key, text in (("title", "Lavish Pal · Writing"), ("link", SITE + "/writing.html"),
                      ("description", "Technical articles by Lavish Pal.")):
        ET.SubElement(channel, key).text = text
    for page in pages:
        url = ET.SubElement(sitemap, "url")
        ET.SubElement(url, "loc").text = SITE + ("/" if page == "index" else f"/{page}.html")
    for p in posts:
        if p.draft:
            continue
        url = ET.SubElement(sitemap, "url")
        ET.SubElement(url, "loc").text = SITE + p.url
        ET.SubElement(url, "lastmod").text = (p.updated or p.date).isoformat()
        item = ET.SubElement(channel, "item")
        stamp = datetime.combine(p.date, time.min, tzinfo=timezone.utc)
        for key, value in (("title", p.title), ("link", SITE + p.url), ("guid", SITE + p.url),
                           ("description", p.description), ("pubDate", format_datetime(stamp))):
            ET.SubElement(item, key).text = value
        for tag in p.tags:
            ET.SubElement(item, "category").text = tag
    for name, root in (("feed.xml", channel_root), ("sitemap.xml", sitemap)):
        ET.indent(root)
        ET.ElementTree(root).write(output / name, encoding="utf-8", xml_declaration=True)
    rules = "Disallow: /" if preview else f"Allow: /\nSitemap: {SITE}/sitemap.xml"
    (output / "robots.txt").write_text(f"User-agent: *\n{rules}\n")
