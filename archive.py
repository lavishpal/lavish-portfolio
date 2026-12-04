"""Render the journal, speaking archive, community roles, and contact links."""
import json
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent
EXTERNAL = 'target="_blank" rel="noopener noreferrer"'


def entries(name):
    return json.loads((ROOT / "content" / name).read_text())


def talks():
    cards = []
    for talk in entries("talks.json"):
        cards.append(f"""
        <article class="card talk-card">
          <a class="section-row" href="{escape(talk['url'])}" {EXTERNAL}>
            <div><img class="talk-image" src="{escape(talk['image'])}" alt="" width="480" height="360" loading="lazy">
            <p class="meta">{escape(talk['event'])} · {talk['year']}</p></div>
            <div><h2>{escape(talk['title'])}</h2>
            <span class="button">Watch talk</span></div>
          </a>
        </article>""")
    return '<div class="entry-list">' + "".join(cards) + "</div>"


def community():
    roles = [
        ("Docs &amp; Deprecations", "Kubernetes Release Team v1.32", "I worked with the release team to document changes, deprecations, and new features during the v1.32 release cycle."),
        ("Maintainer Summit Communications Team", "KubeCon Europe 2025", "I coordinated content and shared Maintainer Summit updates with the CNCF community."),
        ("Core Team Member", "CNCG Gurugram", "I helped organize cloud-native meetups and community events that brought together more than 400 participants."),
    ]
    return "".join(
        f'<article class="card section-row"><span class="meta">{role}</span><div><h2>{org}</h2><p>{work}</p></div></article>'
        for role, org, work in roles
    )


def contact():
    links = [
        ("GitHub", "https://www.github.com/lavishpal"),
        ("LinkedIn", "https://linkedin.com/in/lavish-pal"),
        ("X", "https://x.com/lavishpal408"),
    ]
    social = " ".join(f'<a class="button" href="{url}" {EXTERNAL}>{name}</a>' for name, url in links)
    return f"""
    <section class="card section-row">
      <span class="meta">Greater Noida, India · Open to remote</span>
      <div><h2>Get in touch</h2>
      <p>I’m looking for junior DevOps, SRE, and platform engineering roles. I’m also happy to talk about open source and conference speaking.</p>
      <p><a href="mailto:lvishpal408@gmail.com">lvishpal408@gmail.com</a></p>
      {social}</div>
    </section>"""
