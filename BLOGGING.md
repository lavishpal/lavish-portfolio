# Publishing to the engineering journal

The Python build renders posts from `content/posts/` into static pages at
`/posts/<filename-without-extension>/`. The filename sets the permanent URL.
Use lowercase words separated by hyphens. All eight portfolio pages use the same
navigation and build as the journal.

## Local setup

Use Python 3.12 or newer. The three build dependencies are markdown-it-py
(CommonMark and tables), PyYAML (safe front matter parsing), and Pygments
(code highlighting). The deployed site serves plain HTML, CSS, and JavaScript.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp content/post-template.md content/posts/my-article.md
```

## Write and preview

Edit the new file. Set a title, an ISO publication date such as
`2026-12-04`, a description, a YAML list of tags, and the boolean `draft`.
Keep `draft: true` while writing. Optional fields are `updated` (an ISO date),
`cover_image` (an HTTPS URL or a path such as `/assets/posts/diagram.webp`),
and `original_url` for previously published articles.

Use Markdown paragraphs, headings, emphasis, lists, blockquotes, pipe tables,
links, and images. The template supplies the article title. Begin sections with
`##`. A leading Markdown H1 identical to the title is also supported.
Use labeled fenced code blocks such as `go`, `python`, `bash`, `yaml`,
`json`, `javascript`, or `dockerfile`. Unknown languages render as plain code.
Raw HTML is escaped. Put images in `assets/posts/` and use absolute site paths
in Markdown. Include descriptive alt text for informative images.

```sh
python build.py --drafts
python -m http.server 8000 --bind 127.0.0.1 --directory .preview
```

Visit [local Writing](http://127.0.0.1:8000/writing.html). Re-run the draft build
after edits, then refresh the browser. Drafts are labeled in this preview and
omitted from feeds and sitemaps. Static assets are public files. A draft flag
controls the website output; source committed to a public Git repository is public.

## Publish

Change `draft` to `false`, check the publication date, and build:

```sh
python build.py
python build.py --dist
python -m http.server 8000 --bind 127.0.0.1 --directory dist
```

The default build updates the existing root HTML files and local article pages.
The production build writes the deployable site into `dist/`. Renaming,
removing, or drafting a post removes its old generated article on the next build.
Commit the Markdown, any images, and the regenerated site changes, then push
to the production branch connected to Vercel. For the initial integration,
also commit the Python modules, requirements, assets, and `vercel.json`.
Vercel installs the build dependencies and publishes only `dist/`.

Find the RSS feed at `/feed.xml` and sitemap at `/sitemap.xml`. The canonical
site origin is defined in `blog.py`. Keep it in sync with the production domain.

After the initial integration, a typical article publication uses:

```sh
python build.py
git add content/posts/my-article.md assets/posts/ posts/ writing.html feed.xml sitemap.xml
git commit -m "Publish my article"
git push
```
