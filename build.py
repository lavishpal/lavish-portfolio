"""Regenerate the committed static pages with python3 build.py."""
from html import escape
from pathlib import Path
import argparse
import shutil

import blog
from blog_feeds import article_head, write_feeds
from archive import entries, talks, community, contact
from oss import DATA, open_source, projects

ROOT = Path(__file__).resolve().parent
PAGES = {"Home": "index", "Experience": "experience", "Open Source": "open-source",
         "Projects": "projects", "Writing": "writing", "Talks": "talks", "Community": "community", "Contact": "contact"}

def homepage_sections(posts):
    published = [post for post in posts if not post.draft]
    articles = "".join(
        f'<li><time datetime="{post.date}">{post.date:%b %d, %Y}</time>'
        f'<h3><a href="{post.url}">{escape(post.title)}</a></h3><p>{escape(post.description)}</p></li>'
        for post in published[:2]
    )
    project_items = "".join(
        f'<li><h3>{escape(item["name"])}</h3><p>{escape(item["description"])}</p></li>'
        for item in DATA["projects"]
    )
    recordings = "".join(
        f'<li><span class="meta">{escape(talk["event"])} · {talk["year"]}</span>'
        f'<h3>{escape(talk["title"])}</h3></li>' for talk in entries("talks.json")[:2]
    )
    sections = [
        ("Experience", None, experience(heading="h3")),
        ("Open Source", "Explore contributions", "<p>My contributions include in-memory APK keyring support in apko, schema traversal fixes in Kubernetes reference docs, and CEL admission policies in Kyverno.</p>"),
        ("Projects", "View all projects", f"<ul>{project_items}</ul>"),
        ("Talks", "Explore talks", f"<ul>{recordings}</ul>"),
        ("Writing", "Read all articles", f"<ul>{articles}</ul>"),
        ("Community", "Explore community work", "<p>I contributed to Kubernetes v1.32 release documentation, helped coordinate Maintainer Summit communications at KubeCon Europe, and organized meetups with CNCG Gurugram.</p>"),
        ("Contact", "Get in touch", "<p>I’m based in Greater Noida, India, and open to remote DevOps, SRE, and platform engineering roles. I’m happy to connect about open source and conference speaking, too.</p>"),
    ]
    rendered = []
    for title, action, summary in sections:
        link = f'<a class="section-link" href="{PAGES[title]}.html">{action}</a>' if action else ""
        layout = "home-experience" if title == "Experience" else "section-row"
        rendered.append(f'<section class="home-section {layout}"><h2>{title}</h2><div>{summary}{link}</div></section>')
    return "".join(rendered)


def home(posts):
    return '''<section class="hero" id="about"><div class="hero-copy">
    <h1>Lavish Pal</h1>
    <p>I’m Lavish, a DevOps engineer contributing to Kubernetes, etcd, and apko.
    I review open-source changes and explore software supply chain security through my work on Chainguard’s apko project.</p>
    </div></section>''' + homepage_sections(posts)

def experience(heading="h2"):
    roles = [
      ("Open source", "December 2024 – Present", "Reviewer &amp; Contributor", "Kubernetes · etcd · Kyverno · apko", [
       "Review code design and documentation with Kubernetes maintainers in kubernetes-sigs/reference-docs.",
       "Worked on migrating etcdctl to Cobra and adding CLI plugin support.",
       "Wrote tests and implemented CEL-based admission policies for Kyverno.",
       'Implemented <a href="https://github.com/chainguard-dev/apko/pull/2520" target="_blank" rel="noopener">in-memory APK keyring support</a> in apko to keep build-time keys out of the image filesystem.']),
      ("Mentorship", "September 2025 – November 2025", "Linux Foundation Mentee", "Kubernetes LFX Mentorship", [
       "Collaborated with Kubernetes maintainers on the Python and Go API reference documentation generator, refactoring schema traversal for correctness.",
       "Replaced deprecated GOPATH-based build steps with module-aware workflows.",
       "Improved error handling and logging in the configuration and writer components of the documentation pipeline."]),
      ("Employment", "April 2025 – August 2025", "DevOps Evangelist", "Devtron", [
       "Coordinated tool integrations with product, development, and DevOps teams and open-source maintainers.",
       "Worked with AWS and Azure on marketplace onboarding and co-marketing partnerships.",
       "Built and maintained Linux-based deployment pipelines with GitLab CI, Azure DevOps, and Argo CD.",
       "Deployed containerized applications with Helm and RWX storage, and configured NGINX for request handling.",
       "Monitored CPU usage, throughput, and HTTP 5xx errors with Prometheus and Grafana alerts."])]
    return ''.join(f'<article class="role"><div><small class="meta">{kind}</small><p>{date}</p></div><div><{heading}>{title}</{heading}><strong>{org}</strong><ul>' +
                   ''.join(f'<li>{line}</li>' for line in lines) + '</ul></div></article>' for kind,date,title,org,lines in roles)

def render(title, body, post=None):
    prefix = "../../" if post else ""
    label = escape(post.title if post else title)
    description = escape(post.description if post else f"Lavish Pal’s {title.lower()} portfolio. DevOps engineering, Kubernetes and cloud-native open source.")
    extra = article_head(post) if post else ""
    if title == "Writing":
        extra += f'<link rel="alternate" type="application/rss+xml" title="Lavish Pal · Writing" href="{prefix}feed.xml">'
        extra += f'<link rel="stylesheet" href="{prefix}assets/blog.css"><script defer src="{prefix}assets/blog.js"></script>'
    if post:
        extra += f'<link rel="stylesheet" href="{prefix}assets/highlight.css">'
    nav = ''.join(f'<a href="{prefix}{slug}.html"'+ (' aria-current="page"' if name == title else '') + f'>{name}</a>' for name,slug in PAGES.items())
    heading = '' if post or title == 'Home' else f'<header class="page-title"><h1>{title}</h1></header>'
    footer = '' if title == 'Home' else f'<footer><a class="brand" href="{prefix}index.html">Lavish Pal</a><span>Greater Noida, India</span><a href="{prefix}contact.html">Get in touch</a></footer>'
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{label} · Lavish Pal</title><meta name="description" content="{description}">
<link rel="icon" href="{prefix}assets/mark.svg"><link rel="stylesheet" href="{prefix}assets/site.css"><script src="{prefix}assets/site.js" defer></script>{extra}</head>
<body><a class="skip" href="#main">Skip to content</a><header class="top"><div class="bar"><a class="brand" href="{prefix}index.html">Lavish Pal</a><button hidden id="menu" aria-expanded="false" aria-controls="navigation">Menu</button><nav aria-label="Main" id="navigation">{nav}</nav></div></header>
<main id="main">{heading}{body}</main>{footer}</body></html>'''

def build(output=ROOT, preview=False):
    posts = blog.discover(include_drafts=preview)
    output.mkdir(exist_ok=True)
    if output != ROOT:
        shutil.copytree(ROOT / "assets", output / "assets", dirs_exist_ok=True)
    (output / "assets/highlight.css").write_text(blog.FORMATTER.get_style_defs(".post-body pre"))
    bodies = {"Home": home(posts), "Experience": experience(), "Open Source": open_source(),
              "Projects": projects(), "Writing": blog.listing(posts), "Talks": talks(),
              "Community": community(), "Contact": contact()}
    for title, slug in PAGES.items():
        html = render(title, bodies[title])
        (output / f"{slug}.html").write_text("\n".join(line.rstrip() for line in html.splitlines()) + "\n")
    generated = set()
    marker = "<!-- Generated by build.py from Markdown -->"
    for index, post in enumerate(posts):
        folder = output / "posts" / post.slug
        folder.mkdir(parents=True, exist_ok=True)
        target = folder / "index.html"
        target.write_text(render("Writing", blog.article(posts, index), post) + "\n" + marker + "\n")
        generated.add(target)
    for old in (output / "posts").glob("*/index.html"):
        if old not in generated and old.read_text().rstrip().endswith(marker):
            old.unlink()
            if not any(old.parent.iterdir()):
                old.parent.rmdir()
    write_feeds(output, PAGES.values(), posts, preview)
    print(f"Built {len(PAGES)} portfolio pages and {len(posts)} articles in {output}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Build the static portfolio and Markdown journal.")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--dist", action="store_true", help="build deployable files in dist/")
    mode.add_argument("--drafts", action="store_true", help="include drafts in a separate .preview/ site")
    args = parser.parse_args()
    build(ROOT / ".preview" if args.drafts else ROOT / "dist" if args.dist else ROOT, args.drafts)
