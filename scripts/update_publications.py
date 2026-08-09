#!/usr/bin/env python3
"""OpenAlex에서 논문 정보를 가져와 publications.md를 업데이트하는 스크립트.

Google Scholar(scholarly)는 GitHub Actions IP를 차단해 2026-07~08 3주 연속
실패했으므로 데이터 소스를 OpenAlex API로 교체했다. OpenAlex의 저자 이름
검색은 동명이인 병합 오류로 사용할 수 없어(저자 ID 3개 이상에 분산),
논문 목록은 아래 DOIS 리스트가 단일 진실 원천이다.
새 논문이 나오면 DOI 한 줄만 추가하면 된다.
"""

import json
import re
import sys
import urllib.request
from datetime import datetime

DOIS = [
    "10.1088/1361-6560/ae7ec4",   # Adaptive thresholding for CT MAR via LangGraph (PMB 2026)
    "10.7717/peerj-cs.3161",      # LV mass quantification via MAML (PeerJ CS 2025)
    "10.3390/sym12010119",        # Obstacle avoidance + VSLAM (Symmetry 2020)
    "10.3837/tiis.2020.12.009",   # EER-ASSL (KSII TIIS 2020)
    "10.1007/s11042-019-08285-7", # Dynamic MLML-tree (MTAP 2019)
    "10.3837/tiis.2019.02.015",   # Two-person interaction recognition (KSII TIIS 2019)
    "10.3390/sym11101271",        # Hierarchical open-set detection (Symmetry 2019)
    "10.1016/j.cogsys.2018.06.017",  # Wild facial expression recognition (CSR 2018)
]

SCHOLAR_URL = "https://scholar.google.co.kr/citations?user=cLAlajcAAAAJ&hl=ko"
# OpenAlex가 쓰는 표기 변형을 모두 커버한다
BOLD_NAME = re.compile(r"\b(Yeong ?[Hh]yeon Kim|Kim,? Yeong ?[Hh]yeon|YeongHyeon Kim|Yeong Kim|YH Kim)\b")
# 사이트 전체에서 통일하기로 한 공저자 표기 (OpenAlex 표기 → 사이트 표기)
NORMALIZE_NAMES = {"Phill Kyu Rhee": "Phillkyu Rhee"}


def fetch_work(doi):
    url = f"https://api.openalex.org/works/https://doi.org/{doi}"
    req = urllib.request.Request(url, headers={"User-Agent": "kimyeonghyeon.github.io publications updater"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)


def format_publication(work, doi):
    title = work["display_name"]
    authors = ", ".join(a["author"]["display_name"] for a in work["authorships"])
    for openalex_name, site_name in NORMALIZE_NAMES.items():
        authors = authors.replace(openalex_name, site_name)
    authors = BOLD_NAME.sub(r"**\1**", authors)
    source = (work.get("primary_location") or {}).get("source") or {}
    venue = source.get("display_name")
    if not venue:
        sys.exit(f"❌ No venue for {doi} — fix the DOI or OpenAlex record before publishing")
    year = work["publication_year"]
    citations = work["cited_by_count"]

    md = f"**{title}**  \n{authors}  \n*{venue}*  \n[[Paper]](https://doi.org/{doi})"
    if citations > 0:
        md += f" • {citations} citation{'s' if citations != 1 else ''}"
    return md + "\n\n", year, citations


def h_index(citation_counts):
    ranked = sorted(citation_counts, reverse=True)
    return sum(1 for i, c in enumerate(ranked, start=1) if c >= i)


def update_publications_file(works):
    by_year = {}
    citation_counts = []
    for doi, work in works:
        md, year, citations = format_publication(work, doi)
        by_year.setdefault(year, []).append(md)
        citation_counts.append(citations)

    content = """---
title: "Publications"
layout: "resumate-doc"
url: "/publications/"
summary: "Research Publications"
---

## Journal Articles

"""
    # 연도별 최신순. {.pub-year}는 Goldmark heading attribute로, custom.css의
    # `.resumate-doc h3.pub-year`가 연도를 논문 제목과 구분되는 그룹 라벨로 렌더링한다.
    for year in sorted(by_year, reverse=True):
        content += f"### {year} {{.pub-year}}\n\n"
        for md in by_year[year]:
            content += md + "---\n\n"

    content += f"""## Citation Statistics

- **Total Citations (listed works):** {sum(citation_counts)}
- **h-index (listed works):** {h_index(citation_counts)}
- **i10-index (listed works):** {sum(1 for c in citation_counts if c >= 10)}
- Source: [OpenAlex](https://openalex.org/) • [Google Scholar Profile]({SCHOLAR_URL})

---

## Research Areas

- Artificial Intelligence
- Computer Vision
- Machine Learning
- Data Analysis
- Active Learning
- Object Detection

---

*Last updated: {datetime.now().strftime("%B %Y")}*
"""

    with open("content/publications.md", "w", encoding="utf-8") as f:
        f.write(content)

    # 하드 게이트: 레이아웃 계약과 논문 수가 깨지면 커밋 전에 실패시킨다
    assert 'layout: "resumate-doc"' in content, "front matter layout contract broken"
    assert content.count("[[Paper]]") == len(DOIS), "publication count mismatch vs DOIS"

    print("✅ Publications updated successfully!")
    print(f"   Works: {len(works)}, total citations: {sum(citation_counts)}")


if __name__ == "__main__":
    print("🔄 Fetching data from OpenAlex...")
    try:
        works = [(doi, fetch_work(doi)) for doi in DOIS]
    except Exception as e:
        sys.exit(f"❌ Failed to fetch from OpenAlex: {e}")
    print("📝 Updating publications.md...")
    update_publications_file(works)
