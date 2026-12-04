"""Render the portfolio's verified GitHub entries from contributions.json."""
from datetime import date
from html import escape
from itertools import groupby
import json
from pathlib import Path


DATA = json.loads(Path(__file__).with_name("contributions.json").read_text())
EXTERNAL = 'target="_blank" rel="noopener noreferrer"'


def merge_date(pr):
    day = date.fromisoformat(pr["merged_at"][:10])
    return f'<time datetime="{day}">{day:%b %d, %Y}</time>'


def merged_directory():
    entries = sorted(DATA["directory"], key=lambda item: item["repo"].casefold())
    parts = ['<section class="merged-directory"><div class="section-row"><h2>All Merged Contributions</h2>']
    all_entries = DATA["contributions"] + entries
    repositories = {item["repo"] for item in all_entries}
    parts.append(f'<p>{len(all_entries)} merged pull requests across {len(repositories)} repositories, '
                 f'including the {len(DATA["contributions"])} highlighted above.</p></div>')
    for repo, group in groupby(entries, key=lambda item: item["repo"]):
        prs = list(group)
        parts.append(f'<details><summary>{escape(repo)} <span>({len(prs)})</span></summary><ul>')
        for pr in prs:
            parts.append(f'<li class="section-row directory-entry"><a href="{escape(pr["url"])}" {EXTERNAL}>'
                         f'{escape(pr["title"])} · #{pr["number"]}</a>'
                         f'<small>Merged {merge_date(pr)}</small></li>')
        parts.append('</ul></details>')
    parts.append('</section>')
    return ''.join(parts)


def featured(show_details=False):
    pr = DATA["contributions"][0]
    details = (f'<p class="meta">{pr["repo"]} · {escape(pr["title"])} · {pr["category"]} · {pr["status"]} · {merge_date(pr)}</p>'
               if show_details else "")
    return f"""
    <article class="card featured section-row">
      <div class="meta">Featured open source contribution</div>
      <div><h2>In-memory APK keyring support in apko</h2>
      <p>{escape(pr['description'])}</p>
      {details}
      <div class="feature-links">
        <a class="button" href="{pr['url']}" {EXTERNAL}>View PR #{pr['number']}</a>
        <a href="{pr['release_url']}" {EXTERNAL}>Release {pr['release']}</a>
      </div></div>
    </article>"""


def open_source():
    parts = [featured(show_details=True)]
    for project, entries in groupby(DATA["contributions"][1:], key=lambda item: item["project"]):
        parts.append(f'<section><h2>{escape(project)}</h2><div class="entry-list">')
        for item in entries:
            parts.append(f"""
              <a class="card section-row" href="{item['url']}" {EXTERNAL}>
                <span class="meta">{item['repo']} · #{item['number']}</span>
                <div><h3>{escape(item['title'])}</h3>
                <p>{escape(item['description'])}</p>
                <span class="meta">{item['category']} · {item['status']} · {merge_date(item)}</span></div>
              </a>""")
        parts.append('</div></section>')
    parts.append(merged_directory())
    return ''.join(parts)


def projects():
    cards = []
    for item in DATA["projects"]:
        cards.append(f"""
          <a class="card section-row" href="{item['url']}" {EXTERNAL}>
            <span class="meta">{item['category']}</span>
            <div><h2>{escape(item['name'])}</h2>
            <p>{escape(item['description'])}</p>
            <span class="project-stack">{' · '.join(map(escape, item['stack']))}</span></div>
          </a>""")
    return '<div id="projects" class="entry-list">' + ''.join(cards) + '</div>'
