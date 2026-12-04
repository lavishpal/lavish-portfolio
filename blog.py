"""Load and validate Markdown articles and render their static content."""
from dataclasses import dataclass
from datetime import date
from html import escape
from math import ceil
from pathlib import Path
import re
import unicodedata
from urllib.parse import urlsplit

from markdown_it import MarkdownIt
from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import get_lexer_by_name
from pygments.util import ClassNotFound
import yaml


ROOT = Path(__file__).resolve().parent
SITE = "https://lavish-portfolio-rho.vercel.app"
FORMATTER = HtmlFormatter(nowrap=True, style="native")


@dataclass
class Post:
    slug: str
    title: str
    description: str
    date: date
    updated: date | None
    tags: list[str]
    draft: bool
    cover: str
    original: str
    minutes: int
    html: str
    headings: list

    @property
    def url(self):
        return f"/posts/{self.slug}/"


def colored_code(code, language, attributes):
    try:
        lexer = get_lexer_by_name(language, stripnl=False, ensurenl=False)
    except ClassNotFound:
        return escape(code)
    return highlight(code, lexer, FORMATTER)


def markdown_body(source, title):
    md = MarkdownIt("commonmark", {"html": False, "highlight": colored_code}).enable("table")
    tokens = md.parse(source)
    if (len(tokens) >= 3 and tokens[0].type == "heading_open" and tokens[0].tag == "h1"
            and tokens[1].content.strip() == title):
        tokens = tokens[3:]
    levels = []
    used = set()
    headings = []
    words = []
    for i, token in enumerate(tokens):
        if token.type == "inline":
            words.extend(t.content for t in token.children if t.type in ("text", "code_inline"))
        if token.type != "heading_open":
            continue
        raw_level = int(token.tag[1:])
        while levels and levels[-1] >= raw_level:
            levels.pop()
        levels.append(raw_level)
        token.tag = tokens[i + 2].tag = f"h{min(len(levels) + 1, 6)}"
        label = "".join(t.content for t in tokens[i + 1].children if t.type in ("text", "code_inline", "image"))
        base = re.sub(r"[^\w]+", "-", unicodedata.normalize("NFKC", label).lower()).strip("-") or "section"
        anchor = "section-" + base
        n = 2
        while anchor in used:
            anchor = f"section-{base}-{n}"
            n += 1
        token.attrSet("id", anchor)
        used.add(anchor)
        headings.append((label, anchor, len(levels)))
    return md.renderer.render(tokens, md.options, {}), headings, max(1, ceil(len(" ".join(words).split()) / 200))


def iso_date(value):
    if type(value) is date:
        return value
    if not isinstance(value, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
        raise ValueError("dates must use YYYY-MM-DD")
    return date.fromisoformat(value)


def read_post(path):
    text = path.read_text(encoding="utf-8")
    match = re.match(r"\A---[ \t]*\n(.*?)\n---[ \t]*(?:\n|$)", text, re.S)
    if not match:
        raise ValueError("missing YAML front matter")
    meta = yaml.safe_load(match[1])
    if not isinstance(meta, dict):
        raise ValueError("front matter must be a mapping")
    for key in ("title", "description"):
        if not isinstance(meta.get(key), str) or not meta[key].strip():
            raise ValueError(f"{key} must be nonempty text")
    tags = meta.get("tags")
    if not isinstance(tags, list) or not all(isinstance(t, str) and t.strip() for t in tags):
        raise ValueError("tags must be a list of nonempty strings")
    if type(meta.get("draft")) is not bool:
        raise ValueError("draft must be true or false")
    published = iso_date(meta.get("date"))
    updated = iso_date(meta["updated"]) if "updated" in meta else None
    if updated and updated < published:
        raise ValueError("updated precedes publication")
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", path.stem):
        raise ValueError("use a lowercase hyphen-separated filename")
    cover = meta.get("cover_image", "")
    original = meta.get("original_url", "")
    for key, value in (("cover_image", cover), ("original_url", original)):
        if not isinstance(value, str):
            raise ValueError(f"{key} must be a URL")
        if not value:
            continue
        if key == "cover_image" and value.startswith("/assets/"):
            target = (ROOT / value.lstrip("/")).resolve()
            if not target.is_relative_to(ROOT / "assets") or not target.is_file():
                raise ValueError("cover image does not exist in assets")
        elif urlsplit(value).scheme != "https" or not urlsplit(value).netloc:
            raise ValueError(f"{key} requires HTTPS or a local cover in /assets/")
    body, headings, minutes = markdown_body(text[match.end():], meta["title"])
    return Post(path.stem, meta["title"], meta["description"], published, updated,
                list(dict.fromkeys(tags)), meta["draft"], cover, original, minutes, body, headings)


def discover(include_drafts=False):
    posts = []
    for path in sorted((ROOT / "content/posts").glob("*.md")):
        try:
            post = read_post(path)
        except (ValueError, yaml.YAMLError) as exc:
            raise SystemExit(f"{path.relative_to(ROOT)}: {exc}") from exc
        if include_drafts or not post.draft:
            posts.append(post)
    return sorted(posts, key=lambda p: (p.date, p.slug), reverse=True)


def metadata(post):
    draft = "Draft · " if post.draft else ""
    return f'<span class="meta">{draft}<time datetime="{post.date}">{post.date:%b %d, %Y}</time> · {post.minutes} min read</span>'


def tags_html(post):
    return '<ul class="post-tags" aria-label="Topics">' + "".join(f"<li>{escape(t)}</li>" for t in post.tags) + "</ul>"


def listing(posts):
    tags = sorted({t for p in posts for t in p.tags}, key=str.casefold)
    options = "".join(f'<option>{escape(t)}</option>' for t in tags)
    entries = []
    for p in posts:
        cover = f'<img src="{escape(p.cover)}" alt="" loading="lazy">' if p.cover else ""
        entries.append(f'''<article class="card journal-entry post-entry section-row"><div>
          {metadata(p)}{cover}</div><div><h2><a href="{p.url}">{escape(p.title)}</a></h2>
          <p>{escape(p.description)}</p>{tags_html(p)}</div></article>''')
    empty = " hidden" if posts else ""
    return f'''<div class="writing-tools" hidden>
      <label>Search articles<input type="search" placeholder="Title or description"></label>
      <label>Topic<select><option value="">All topics</option>{options}</select></label></div>
      <div id="post-list">{"".join(entries)}</div><p id="no-posts" role="status"{empty}>No articles match.</p>
      <p><a href="https://lavishblog.hashnode.dev/">Hashnode archive</a></p>'''


def article(posts, index):
    p = posts[index]
    toc = ""
    if p.headings:
        links = "".join(f'<li class="depth-{depth}"><a href="#{anchor}">{escape(label)}</a></li>'
                        for label, anchor, depth in p.headings)
        toc = f'<details class="post-toc" open><summary>On this page</summary><ul>{links}</ul></details>'
    adjacent = []
    for label, neighbor in (("Older", index + 1), ("Newer", index - 1)):
        if 0 <= neighbor < len(posts):
            other = posts[neighbor]
            adjacent.append(f'<a href="{other.url}"><small>{label}</small>{escape(other.title)}</a>')
    updated = f' · Updated <time datetime="{p.updated}">{p.updated:%b %d, %Y}</time>' if p.updated else ""
    original = f'<p><a href="{escape(p.original)}">Originally published on Hashnode</a></p>' if p.original else ""
    cover = f'<img class="post-cover" src="{escape(p.cover)}" alt="">' if p.cover else ""
    return f'''<article class="post section-row"><div><a href="/writing.html">Back to Writing</a></div><div class="reading-column"><header>
      <h1>{escape(p.title)}</h1><p>{escape(p.description)}</p>{metadata(p)}{updated}{tags_html(p)}</header>
      {cover}{toc}<div class="post-body">{p.html}</div>{original}</div></article>
      <nav class="post-neighbors" aria-label="Related articles">{"".join(adjacent)}</nav>'''
