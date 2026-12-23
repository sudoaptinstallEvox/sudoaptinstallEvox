"""Draws assets/dive/sonar.svg: a year of GitHub contributions as seabed relief.

Standard library only. Run by .github/workflows/sonar.yml with the built-in token.
"""
import json
import os
import urllib.request
from datetime import date
from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets" / "dive" / "sonar.svg"
W, H = 880, 400
LEFT, RIGHT, FLOOR, PEAK = 40, 840, 270, 150
SHADES = ["#f2b27c", "#c9776b", "#5fb3b3", "#8fc3c9", "#3f7f93"]

QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount } }
      }
    }
    repositories(first: 100, ownerAffiliations: OWNER, isFork: false, privacy: PUBLIC) {
      totalCount
      nodes {
        stargazerCount
        languages(first: 20, orderBy: {field: SIZE, direction: DESC}) {
          edges { size node { name } }
        }
      }
    }
  }
}
"""


def fetch(login, token):
    request = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": login}}).encode(),
        headers={"Authorization": f"Bearer {token}", "User-Agent": "sonar"},
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        body = json.load(response)
    if body.get("errors") or not (body.get("data") or {}).get("user"):
        raise SystemExit(f"GitHub API error: {body.get('errors')}")
    return body["data"]["user"]


def longest_streak(days):
    best = run = 0
    for day in days:
        run = run + 1 if day["contributionCount"] else 0
        best = max(best, run)
    return best


def languages(repos):
    sizes = {}
    for repo in repos:
        for edge in repo["languages"]["edges"]:
            name = edge["node"]["name"]
            sizes[name] = sizes.get(name, 0) + edge["size"]
    total = sum(sizes.values())
    ranked = sorted(sizes.items(), key=lambda item: -item[1])
    top = [(name, size / total) for name, size in ranked[:4]]
    if len(ranked) > 4:
        top.append(("Other", sum(size for _, size in ranked[4:]) / total))
    return top


def text(x, y, content, size=18, fill="#9cc9cf", weight=400, anchor="start"):
    return (f'<text x="{x:.0f}" y="{y}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}">{escape(str(content))}</text>')


def relief(weeks):
    """Weekly totals as a smooth ridge. Square root scale keeps quiet weeks visible."""
    totals = [sum(d["contributionCount"] for d in w["contributionDays"]) for w in weeks]
    top = max(max(totals), 1) ** 0.5
    step = (RIGHT - LEFT) / max(len(totals) - 1, 1)
    points = [(LEFT + i * step, FLOOR - (n ** 0.5 / top) * (FLOOR - PEAK))
              for i, n in enumerate(totals)]
    line = f"M{points[0][0]:.1f} {points[0][1]:.1f}"
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        mid = (x0 + x1) / 2
        line += f"C{mid:.1f} {y0:.1f} {mid:.1f} {y1:.1f} {x1:.1f} {y1:.1f}"
    parts = [f'<path d="{line}L{RIGHT} {FLOOR}L{LEFT} {FLOOR}Z" fill="url(#rock)"/>',
             f'<path d="{line}" fill="none" stroke="#f2b27c" stroke-width="2.5" '
             'stroke-linejoin="round"/>']
    previous, last_x = None, -100
    for i, week in enumerate(weeks):
        month = date.fromisoformat(week["contributionDays"][0]["date"]).strftime("%b")
        x = LEFT + i * step
        if month != previous and i and x - last_x > 50 and x < RIGHT - 25:
            parts.append(text(x, FLOOR + 24, month, 15))
            last_x = x
        previous = month
    return "".join(parts)


def draw(user):
    if user is None:
        body = text(W / 2, 190, "Sonar warming up", 30, "#fff", 800, "middle")
        body += text(W / 2, 226, "First reading lands when the workflow runs.", 20, anchor="middle")
        label = "Contribution sonar, waiting for its first reading"
    else:
        calendar = user["contributionsCollection"]["contributionCalendar"]
        days = [d for w in calendar["weeks"] for d in w["contributionDays"]]
        repos = user["repositories"]
        stats = [(calendar["totalContributions"], "contributions this year"),
                 (longest_streak(days), "days, longest streak"),
                 (repos["totalCount"], "public repos"),
                 (sum(r["stargazerCount"] for r in repos["nodes"]), "stars")]
        body = "".join(text(x, 62, value, 38, "#fff", 800) + text(x, 90, name, 18)
                       for x, (value, name) in zip((40, 310, 560, 740), stats))
        body += relief(calendar["weeks"])
        x = LEFT
        for i, (name, share) in enumerate(languages(repos["nodes"])):
            width = share * (RIGHT - LEFT)
            body += (f'<rect x="{x:.1f}" y="318" width="{max(width - 3, 1):.1f}" height="12" '
                     f'rx="2" fill="{SHADES[i]}"/>')
            x += width
            column = LEFT + i * 162
            body += f'<circle cx="{column + 6}" cy="359" r="6" fill="{SHADES[i]}"/>'
            body += text(column + 20, 365, f"{name} {share:.0%}", 17, "#fbe0bd")
        label = ", ".join(f"{value} {name}" for value, name in stats)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="'Helvetica Neue',Helvetica,Arial,sans-serif" role="img" aria-label="{escape(label)}">
<defs><linearGradient id="sea" x2="0" y2="1"><stop stop-color="#0d4055"/><stop offset="1" stop-color="#051827"/></linearGradient>
<linearGradient id="rock" x2="0" y2="1"><stop stop-color="#c9776b" stop-opacity=".75"/><stop offset="1" stop-color="#0d4055" stop-opacity=".5"/></linearGradient>
<linearGradient id="ping"><stop stop-color="#7fe0d0" stop-opacity="0"/><stop offset="1" stop-color="#7fe0d0" stop-opacity=".3"/></linearGradient></defs>
<style>.p{{animation:p 9s linear infinite}}@keyframes p{{from{{transform:translateX(0)}}to{{transform:translateX(800px)}}}}@media (prefers-reduced-motion:reduce){{.p{{display:none}}}}</style>
<rect width="{W}" height="{H}" rx="14" fill="url(#sea)"/>
<svg x="{LEFT}" y="{PEAK - 20}" width="{RIGHT - LEFT}" height="{FLOOR - PEAK + 20}"><rect class="p" x="-120" width="120" height="100%" fill="url(#ping)"/></svg>
{body}</svg>
"""


if __name__ == "__main__":
    token = os.environ.get("GITHUB_TOKEN")
    login = os.environ.get("PROFILE_LOGIN", "sudoaptinstallEvox")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(draw(fetch(login, token) if token else None), encoding="utf-8")
