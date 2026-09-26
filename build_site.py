#!/usr/bin/env python3
"""Generate index.html from each project's site_card.json.

Run from anywhere:  python3 build_site.py
Project folders are expected next to this repo (../<repo>/site_card.json).
"""
import html
import json
import shutil
from pathlib import Path

SITE = Path(__file__).resolve().parent
PROJECTS_DIR = SITE.parent
GITHUB = "https://github.com/MuradEyvazovv"
ORDER = [
    "multi-agent-rl-degraded-comms",
    "boston-311-on-time-prediction",
    "bank-churn-profit-model",
    "bluebikes-demand-forecast",
    "tiny-vision-edge-models",
]


def card_html(card, fig_rel):
    tags = "".join(f"<li>{html.escape(t)}</li>" for t in card.get("tags", []))
    repo_url = f"{GITHUB}/{card['repo']}"
    img = (f'<a class="shot" href="{repo_url}"><img src="{fig_rel}" alt="{html.escape(card["title"])} result chart" '
           f'loading="lazy"></a>') if fig_rel else ""
    return f"""
      <article class="project">
        {img}
        <div class="body">
          <h3><a href="{repo_url}">{html.escape(card['title'])}</a></h3>
          <p class="summary">{html.escape(card['summary'])}</p>
          <p class="headline">{html.escape(card['headline'])}</p>
          <ul class="tags">{tags}</ul>
          <a class="more" href="{repo_url}#readme">Code, results &amp; write-up &rarr;</a>
        </div>
      </article>"""


def main():
    cards = []
    assets = SITE / "assets" / "projects"
    assets.mkdir(parents=True, exist_ok=True)
    for repo in ORDER:
        path = PROJECTS_DIR / repo / "site_card.json"
        if not path.exists():
            print(f"skip {repo}: no site_card.json yet")
            continue
        card = json.loads(path.read_text())
        card.setdefault("repo", repo)
        fig_rel = ""
        fig = PROJECTS_DIR / repo / card.get("figure", "")
        if card.get("figure") and fig.is_file():
            dest = assets / f"{repo}{fig.suffix}"
            shutil.copyfile(fig, dest)
            fig_rel = f"assets/projects/{dest.name}"
        cards.append(card_html(card, fig_rel))
    template = (SITE / "template.html").read_text()
    (SITE / "index.html").write_text(template.replace("<!--PROJECTS-->", "".join(cards)))
    print(f"wrote index.html with {len(cards)} project(s)")


if __name__ == "__main__":
    main()
