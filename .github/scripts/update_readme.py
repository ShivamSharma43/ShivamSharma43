#!/usr/bin/env python3
"""Refresh the generated blocks of README.md from the GitHub search API.

Blocks are delimited by <!-- NAME:START --> / <!-- NAME:END --> markers:
  STATS      totals + one badge per organisation
  HIGHLIGHTS curated table, with live merged counts per project
  LATEST     the most recent upstream pull requests and their status
  ALL        every merged upstream pull request, grouped by repository

Runs with only the standard library. Set GITHUB_TOKEN (or GH_TOKEN) to avoid
the unauthenticated search rate limit.
"""
from __future__ import annotations

import datetime as dt
import html
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request
from collections import Counter, defaultdict
from pathlib import Path

USER = "ShivamSharma43"
# Own repos, team/hackathon repos and internship repos are not "upstream" work.
EXCLUDE_OWNERS = {USER.lower(), "amazon-ml-challenge-2026", "mojingo"}
README = Path(__file__).resolve().parents[2] / "README.md"
TOKEN = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")

# owner (lower-case) -> (badge label, colour, simple-icons logo or "")
ORGS = {
    "microsoft": ("Microsoft", "0078D4", "microsoft"),
    "googlecloudplatform": ("Google Cloud", "4285F4", "googlecloud"),
    "apache": ("Apache", "D22128", "apache"),
    "elastic": ("Elastic", "005571", "elastic"),
    "nvidia": ("NVIDIA", "76B900", "nvidia"),
    "nvidia-nemo": ("NVIDIA", "76B900", "nvidia"),
    "a2aproject": ("A2A · Linux Foundation", "6E56CF", "linuxfoundation"),
    "livekit": ("LiveKit", "FF6352", ""),
    "open-telemetry": ("OpenTelemetry", "425CC7", "opentelemetry"),
    "k8sgpt-ai": ("k8sgpt", "326CE5", "kubernetes"),
    "feast-dev": ("Feast", "E0533B", ""),
    "docling-project": ("Docling", "5B3FD1", ""),
}

# Curated highlights. Counts are filled in live from the merged PR list.
HIGHLIGHTS = [
    (["microsoft/agent-governance-toolkit"], "Microsoft Agent Governance Toolkit",
     "SLO burn rate computed against the allowed error ratio "
     "([#4287](https://github.com/microsoft/agent-governance-toolkit/pull/4287)); circuit breaker frees "
     "its HALF_OPEN probe slot when the probe is cancelled "
     "([#4278](https://github.com/microsoft/agent-governance-toolkit/pull/4278))"),
    (["microsoft/PyRIT"], "Microsoft PyRIT",
     "Non-BMP characters written as surrogate pairs in `UnicodeReplacementConverter` "
     "([#3132](https://github.com/microsoft/PyRIT/pull/3132)); converter identifiers now include every "
     "setting that changes output ([#3288](https://github.com/microsoft/PyRIT/pull/3288))"),
    (["GoogleCloudPlatform/k8s-aibom"], "Google Cloud k8s-aibom",
     "AI-BOM scraper detects TF Serving, TorchServe, KServe, Xinference and Aphrodite "
     "([#190](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/190), "
     "[#198](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/198)); controller emits "
     "`NamespaceObserved` events ([#187](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/187))"),
    (["elastic/connectors"], "Elastic Connectors",
     "Syncs fail loudly when the index total-fields limit is hit instead of dropping documents "
     "([#4578](https://github.com/elastic/connectors/pull/4578)); Box pagination stops after the last page "
     "([#4623](https://github.com/elastic/connectors/pull/4623))"),
    (["apache/devlake"], "Apache DevLake",
     "Tempo and Taiga collectors page through every result instead of silently stopping early "
     "([#9321](https://github.com/apache/devlake/pull/9321), [#9341](https://github.com/apache/devlake/pull/9341))"),
    (["apache/iceberg-python", "apache/arrow-go", "apache/iceberg-go"], "Apache Arrow & Iceberg",
     "Decimals between -1 and 1 round the right way ([arrow-go#1589](https://github.com/apache/arrow-go/pull/1589)); "
     "string-to-decimal casts that would round are rejected ([iceberg-go#2458](https://github.com/apache/iceberg-go/pull/2458))"),
    (["NVIDIA/NeMo-Agent-Toolkit", "NVIDIA-NeMo/Speech"], "NVIDIA NeMo",
     "Semantic Kernel streaming keeps working under the profiler and records total tokens "
     "([#2572](https://github.com/NVIDIA/NeMo-Agent-Toolkit/pull/2572))"),
    (["a2aproject/a2a-python", "a2aproject/a2a-go"], "A2A Protocol SDKs",
     "Canceler panics are reported during concurrent cancellation "
     "([a2a-go#535](https://github.com/a2aproject/a2a-go/pull/535)); malformed v0.3 JSON-RPC responses raise A2A errors "
     "([a2a-python#1435](https://github.com/a2aproject/a2a-python/pull/1435))"),
    (["livekit/agents"], "LiveKit Agents",
     "Per-call `language` passed to `recognize()` no longer leaks into later calls "
     "([#8054](https://github.com/livekit/agents/pull/8054))"),
    (["open-telemetry/opentelemetry-operator"], "OpenTelemetry Operator",
     "Target allocator pod honours `dnsPolicy` and `hostPID` "
     "([#5951](https://github.com/open-telemetry/opentelemetry-operator/pull/5951), "
     "[#5961](https://github.com/open-telemetry/opentelemetry-operator/pull/5961))"),
    (["docling-project/docling", "feast-dev/feast", "k8sgpt-ai/k8sgpt"], "Docling · Feast · k8sgpt",
     "Patent tables keep sub- and superscripts in rich cells ([docling#5236](https://github.com/docling-project/docling/pull/5236)); "
     "ClickHouse point-in-time join fix ([feast#7152](https://github.com/feast-dev/feast/pull/7152)); "
     "HPA analyzer only requires requests on utilization-scaled targets "
     "([k8sgpt#1971](https://github.com/k8sgpt-ai/k8sgpt/pull/1971))"),
]


def api(url: str) -> dict:
    headers = {"Accept": "application/vnd.github+json", "User-Agent": f"{USER}-profile-readme"}
    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"
    for attempt in range(5):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=30) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:  # secondary rate limit: back off and retry
            if e.code in (403, 429) and attempt < 4:
                time.sleep(15 * (attempt + 1))
                continue
            raise
    raise RuntimeError("unreachable")


def search(query: str, limit: int = 1000) -> tuple[list[dict], int]:
    items, page, total = [], 1, 0
    while len(items) < limit:
        qs = urllib.parse.urlencode({"q": query, "per_page": 100, "page": page, "sort": "created", "order": "desc"})
        data = api(f"https://api.github.com/search/issues?{qs}")
        total = data["total_count"]
        items += data["items"]
        if len(data["items"]) < 100 or len(items) >= min(total, 1000):
            break
        page += 1
    return items[:limit], total


def repo_of(item: dict) -> str:
    return "/".join(item["repository_url"].split("/")[-2:])


def upstream(items: list[dict]) -> list[dict]:
    return [i for i in items if repo_of(i).split("/")[0].lower() not in EXCLUDE_OWNERS]


def esc_badge(s: str) -> str:
    return urllib.parse.quote(s.replace("-", "--").replace("_", "__"), safe="")


def badge(label: str, message: str, color: str, logo: str = "", style: str = "for-the-badge") -> str:
    url = f"https://img.shields.io/badge/{esc_badge(label)}-{esc_badge(message)}-{color}?style={style}"
    if logo:
        url += f"&logo={logo}&logoColor=white"
    return url


def pulls_link(repos: list[str], merged: bool = True) -> str:
    q = f"is:pr author:{USER}" + (" is:merged" if merged else "") + "".join(f" repo:{r}" for r in repos)
    return "https://github.com/pulls?q=" + urllib.parse.quote(q)


def title(item: dict) -> str:
    t = html.escape(item["title"].strip(), quote=False)
    return t.replace("|", "\\|")


def render_stats(merged: list[dict], open_total: int) -> str:
    repos = Counter(repo_of(i) for i in merged)
    orgs: Counter = Counter()
    for repo, n in repos.items():
        owner = repo.split("/")[0].lower()
        orgs[ORGS.get(owner, (repo.split("/")[0], "24292F", ""))] += n
    first = min(i["pull_request"]["merged_at"] or i["closed_at"] for i in merged)[:10]
    since = dt.date.fromisoformat(first).strftime("%b %Y")
    top = [
        f'<a href="{pulls_link([])}"><img src="{badge("merged upstream", f"{len(merged)} PRs", "8B5CF6", "git")}" alt="{len(merged)} merged pull requests"/></a>',
        f'<img src="{badge("projects", str(len(repos)), "0891B2", "github")}" alt="{len(repos)} projects"/>',
        f'<a href="{pulls_link([], merged=False)}+is%3Aopen"><img src="{badge("in review", f"{open_total} PRs", "16A34A", "githubactions")}" alt="{open_total} pull requests in review"/></a>',
        f'<img src="{badge("since", since, "334155", "")}" alt="since {since}"/>',
    ]
    org_badges = [
        f'<img src="{badge(label, str(n), color, logo, "flat-square")}" alt="{label}: {n} merged"/>'
        for (label, color, logo), n in orgs.most_common()
    ]
    return "<p align=\"center\">\n  " + "\n  ".join(top) + "\n</p>\n<p align=\"center\">\n  " + "\n  ".join(org_badges) + "\n</p>"


def render_highlights(merged: list[dict]) -> str:
    counts = Counter(repo_of(i).lower() for i in merged)
    rows = ["| Project | ⭐ Stars | Merged | One fix from there |", "|:--|:--:|:--:|:--|"]
    rows_by_count = sorted(
        ((sum(counts[r.lower()] for r in repos), repos, name, text) for repos, name, text in HIGHLIGHTS),
        key=lambda row: -row[0],
    )
    for n, repos, name, text in rows_by_count:
        stars = (
            f'<img src="https://img.shields.io/github/stars/{repos[0]}?style=flat-square&label=&color=1f2937" '
            f'alt="{repos[0]} stars"/>'
        )
        rows.append(f"| **[{name}]({pulls_link(repos)})** | {stars} | **{n}** | {text} |")
    return "\n".join(rows)


def render_latest(recent: list[dict]) -> str:
    rows = ["| Repository | Pull request | Status |", "|:--|:--|:--:|"]
    shown = 0
    for item in recent:
        merged = item.get("pull_request", {}).get("merged_at")
        if item["state"] == "closed" and not merged:
            continue  # closed without merging
        status = (
            '<img src="https://img.shields.io/badge/merged-8957E5?style=flat-square&logo=git&logoColor=white" alt="merged"/>'
            if merged else
            '<img src="https://img.shields.io/badge/in%20review-1F883D?style=flat-square&logo=github&logoColor=white" alt="in review"/>'
        )
        repo = repo_of(item)
        rows.append(f"| [{repo}](https://github.com/{repo}) | [{title(item)}]({item['html_url']}) | {status} |")
        shown += 1
        if shown == 8:
            break
    return "\n".join(rows)


def render_all(merged: list[dict]) -> str:
    by_repo: dict[str, list[dict]] = defaultdict(list)
    for i in merged:
        by_repo[repo_of(i)].append(i)
    out = [
        "<details>",
        f"<summary><b>📜 All {len(merged)} merged pull requests, grouped by project (click to expand)</b></summary>",
        "<br/>",
        "",
    ]
    for repo, items in sorted(by_repo.items(), key=lambda kv: (-len(kv[1]), kv[0].lower())):
        out.append(f"**[{repo}]({pulls_link([repo])})** · {len(items)}")
        out.append("")
        for i in sorted(items, key=lambda x: x["pull_request"]["merged_at"] or "", reverse=True):
            out.append(f"- [#{i['number']}]({i['html_url']}) {title(i)}")
        out.append("")
    out.append("</details>")
    return "\n".join(out)


def replace_block(text: str, name: str, body: str) -> str:
    pattern = re.compile(rf"(<!-- {name}:START -->)(.*?)(<!-- {name}:END -->)", re.S)
    if not pattern.search(text):
        sys.exit(f"README is missing the {name} markers")
    return pattern.sub(lambda m: f"{m.group(1)}\n{body}\n{m.group(3)}", text)


def main() -> None:
    merged, _ = search(f"author:{USER} type:pr is:merged -user:{USER}")
    merged = upstream(merged)
    _, open_total = search(f"author:{USER} type:pr is:open -user:{USER}", limit=1)
    recent, _ = search(f"author:{USER} type:pr -user:{USER}", limit=40)
    recent = upstream(recent)

    text = README.read_text(encoding="utf-8")
    text = replace_block(text, "STATS", render_stats(merged, open_total))
    text = replace_block(text, "HIGHLIGHTS", render_highlights(merged))
    text = replace_block(text, "LATEST", render_latest(recent))
    text = replace_block(text, "ALL", render_all(merged))
    stamp = dt.datetime.now(dt.timezone.utc).strftime("%d %b %Y")
    text = re.sub(r"(<!-- UPDATED -->).*?(<!-- /UPDATED -->)", rf"\g<1>{stamp}\g<2>", text)
    README.write_text(text, encoding="utf-8")
    print(f"merged={len(merged)} open={open_total} repos={len({repo_of(i) for i in merged})}")


if __name__ == "__main__":
    main()
