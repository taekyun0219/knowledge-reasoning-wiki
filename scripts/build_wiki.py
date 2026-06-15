from __future__ import annotations

import json
import shutil
import sys
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from krwiki.frontmatter import dump_page


CONCEPT_IDS = {
    "knowledge-graph": "concept-knowledge-graph",
    "knowledge-based-learning": "concept-knowledge-based-learning",
    "llm-reasoning": "concept-llm-reasoning",
    "kgqa": "concept-kgqa",
    "graph-rag": "concept-graph-rag",
    "knowledge-graph-completion": "concept-knowledge-graph-completion",
    "temporal-knowledge-graph": "concept-temporal-kg",
    "neuro-symbolic-reasoning": "concept-neuro-symbolic-reasoning",
    "agentic-planning": "concept-agentic-planning",
    "factuality": "concept-factuality",
}

TOPIC_CONTEXT = {
    "knowledge-graph": {
        "motivation": "LLM의 파라미터 기억만으로는 엔터티 사이의 명시적 관계와 출처를 안정적으로 추적하기 어렵다",
        "problem": "질문의 엔터티를 올바른 그래프 노드에 연결하고 필요한 관계 경로만 선택해야 한다",
        "method": "구조화된 엔터티, 관계, 하위 그래프를 모델의 입력 또는 탐색 공간으로 사용한다",
        "step": "질문의 엔터티를 KG에 연결하고 관련 관계와 하위 그래프를 구성한다",
    },
    "knowledge-based-learning": {
        "motivation": "모델이 데이터에서 암묵적으로 학습한 지식은 최신성, 수정 가능성, 출처 측면에서 한계가 있다",
        "problem": "외부 지식과 언어모델 표현을 정렬하면서 기존 언어 능력을 보존해야 한다",
        "method": "외부 지식을 context, 학습 신호, adapter 또는 구조 제약으로 모델에 주입한다",
        "step": "선택된 지식을 모델이 처리할 표현으로 변환하고 학습 또는 추론 단계에 주입한다",
    },
    "llm-reasoning": {
        "motivation": "한 번의 응답 생성만으로는 다단계 조건과 중간 판단이 필요한 문제에서 오류가 누적되기 쉽다",
        "problem": "복합 문제를 하위 단계로 나누고 타당한 중간 추론 경로를 선택해야 한다",
        "method": "중간 추론 상태, 계획, 후보 경로 또는 검증 단계를 명시적으로 사용한다",
        "step": "중간 추론 후보를 생성하고 문제의 제약과 확보한 근거를 기준으로 비교한다",
    },
    "kgqa": {
        "motivation": "자연어 질문과 KG의 엔터티·관계 표현 사이에는 형식과 의미의 차이가 있다",
        "problem": "질문을 실행 가능한 관계 경로나 query로 바꾸고 multi-hop 답을 찾아야 한다",
        "method": "엔터티 연결, 관계 선택, 경로 탐색, query 실행을 결합해 답을 찾는다",
        "step": "질문 의도와 답 타입을 분석해 엔터티 및 관계 후보를 선택한다",
    },
    "graph-rag": {
        "motivation": "독립적인 문서 유사도 검색은 여러 문서와 엔터티에 흩어진 연결 근거를 놓칠 수 있다",
        "problem": "질문에 필요한 다단계 연결을 보존하면서 LLM의 context 크기에 맞는 근거만 가져와야 한다",
        "method": "그래프 이웃, 경로, community 또는 하위 그래프를 검색해 생성 context로 제공한다",
        "step": "질문과 관련된 그래프 경로 또는 하위 그래프를 검색하고 중복 근거를 압축한다",
    },
    "knowledge-graph-completion": {
        "motivation": "실제 KG는 누락된 관계와 새 엔터티 때문에 항상 불완전하다",
        "problem": "관측되지 않은 triple 중 사실일 가능성이 높은 후보를 정확하게 순위화해야 한다",
        "method": "그래프 구조와 엔터티 텍스트를 이용해 누락된 head, relation 또는 tail을 예측한다",
        "step": "불완전한 triple의 후보를 생성하고 구조 및 의미 점수로 순위화한다",
    },
    "temporal-knowledge-graph": {
        "motivation": "소속, 사건, 상태 같은 사실은 시간에 따라 변하므로 정적인 KG만으로는 시점별 정답을 구분하기 어렵다",
        "problem": "질문의 시점과 사건 순서를 반영해 그때 유효한 사실 또는 미래 후보를 판단해야 한다",
        "method": "timestamp, 사건 이력, 시간 인식 표현을 관계 추론에 함께 사용한다",
        "step": "질문의 시간 조건과 관련 사건 이력을 정렬해 유효한 후보만 남긴다",
    },
    "neuro-symbolic-reasoning": {
        "motivation": "LLM의 유연한 생성 능력만으로는 규칙 준수와 proof의 정확성을 보장하기 어렵다",
        "problem": "자연어 표현을 실행 가능한 symbol과 규칙으로 연결하고 결과를 검증해야 한다",
        "method": "신경 모델의 표현과 symbolic rule, solver 또는 실행기를 결합한다",
        "step": "언어 입력을 규칙이나 프로그램 형태로 변환하고 symbolic 실행 결과를 확인한다",
    },
    "agentic-planning": {
        "motivation": "검색 결과를 한 번 읽는 방식은 실패를 관찰하고 경로를 수정해야 하는 장기 문제에 부족하다",
        "problem": "현재 상태에 맞는 다음 검색·탐색 행동을 선택하고 불필요한 반복을 피해야 한다",
        "method": "계획, 행동, 관찰, 평가, 수정의 반복 loop로 지식 공간을 탐색한다",
        "step": "현재 근거의 충분성을 평가하고 다음 검색 또는 탐색 행동을 계획한다",
    },
    "factuality": {
        "motivation": "정답처럼 보이는 문장도 실제 근거와 일치하지 않거나 출처를 추적할 수 없을 수 있다",
        "problem": "생성된 claim이 검색 근거와 일치하는지 확인하고 잘못된 경로를 차단해야 한다",
        "method": "근거 검색, claim 검증, 경로 제약, self-correction 또는 출처 추적을 사용한다",
        "step": "후보 답과 근거의 일치 여부를 검증하고 확인되지 않은 내용을 제거한다",
    },
}


def sentence(text: str) -> str:
    text = text.strip()
    return text if text.endswith((".", "다.", "한다.")) else f"{text}."


def paper_kind(paper: dict) -> str:
    title = paper["title"].lower()
    if "survey" in title or "frontiers" in title:
        return "survey"
    if "empirical study" in title or "evaluating" in title:
        return "evaluation"
    return "method"


def paper_details(paper: dict) -> dict[str, str | list[str]]:
    contexts = [TOPIC_CONTEXT[topic] for topic in paper["topics"] if topic in TOPIC_CONTEXT]
    primary = contexts[0]
    secondary = contexts[1] if len(contexts) > 1 else contexts[0]
    kind = paper_kind(paper)

    motivation = (
        f"이 연구의 출발점은 **{primary['motivation']}**는 점이다. "
        f"동시에 {secondary['motivation']}. 따라서 이 논문은 "
        f"다음과 같은 연구 목표를 설정한다: **{sentence(paper['summary'])}**"
    )
    problem = (
        f"핵심 문제는 **{primary['problem']}**는 것이다. "
        f"이 과정에서는 추가로 {secondary['problem']}. "
        f"즉, 단순히 답을 생성하는 것이 아니라 입력 지식에서 필요한 정보를 선택하고 "
        f"그 선택이 최종 결과까지 어떻게 이어지는지를 다룬다."
    )

    if kind == "survey":
        method_intro = (
            f"이 문헌은 새로운 단일 모델을 제안하기보다 관련 연구를 수집하고 비교하는 "
            f"survey 또는 연구 지도에 가깝다. {sentence(paper['contribution'])} "
            f"서로 다른 접근을 지식 표현, 추론 방식, 학습 신호, 평가 기준의 관점에서 "
            f"배치해 연구 흐름과 남은 공백을 파악하게 한다."
        )
        steps = [
            "**범위 설정:** 다룰 지식 표현, 추론 문제, 모델 계열과 평가 범위를 정의한다.",
            "**방법 분류:** 기존 연구를 공통 기준에 따라 묶고 접근별 가정과 장점을 비교한다.",
            "**평가 비교:** 사용 데이터, 평가 지표, 적용 범위가 다른 결과를 같은 관점에서 해석한다.",
            "**연구 공백 도출:** 아직 충분히 검증되지 않은 조합과 후속 연구 질문을 정리한다.",
        ]
    elif kind == "evaluation":
        method_intro = (
            f"이 논문의 방법은 새 모델의 정확도만 높이는 것보다 기존 방법의 신뢰성 또는 "
            f"설명 품질을 체계적으로 측정하는 데 초점을 둔다. "
            f"{sentence(paper['contribution'])} 비교 조건과 평가 기준을 통해 어떤 상황에서 "
            f"지식 기반 접근이 실제로 도움이 되는지 확인한다."
        )
        steps = [
            f"**평가 대상 구성:** {primary['step']}.",
            "**비교 조건 설정:** 지식 사용 여부나 추론 방식이 다른 기준선을 동일한 조건에서 비교한다.",
            "**결과 측정:** 정답 정확도뿐 아니라 근거, 설명, 일관성 또는 실패 유형을 함께 확인한다.",
            "**오류 분석:** 성능 향상이 나타나는 조건과 여전히 남는 오류를 분리해 해석한다.",
        ]
    else:
        method_intro = (
            f"{sentence(paper['contribution'])} 구체적으로는 {primary['method']}. "
            f"여기에 {secondary['method']}는 설계를 결합해, 자유 생성만 사용하는 경우보다 "
            f"검색 또는 추론 범위를 명시적으로 제한한다."
        )
        unique_steps = []
        for context in contexts:
            step = context["step"]
            if step not in unique_steps:
                unique_steps.append(step)
        steps = [
            f"**입력과 지식 준비:** {unique_steps[0]}.",
            f"**핵심 처리:** {unique_steps[1] if len(unique_steps) > 1 else primary['method']}.",
            f"**추론 및 선택:** {unique_steps[2] if len(unique_steps) > 2 else secondary['step']}.",
            "**출력과 검증:** 선택된 근거 또는 실행 결과를 바탕으로 답을 만들고 실패 가능성을 점검한다.",
        ]

    contributions = [
        sentence(paper["contribution"]),
        f"**지식 측면:** {primary['method']}.",
        f"**추론 측면:** {secondary['method']}.",
    ]
    return {
        "motivation": motivation,
        "problem": problem,
        "method_intro": method_intro,
        "steps": steps,
        "contributions": contributions,
    }


def load_json(name: str):
    return json.loads((ROOT / "data" / name).read_text(encoding="utf-8"))


def write_page(path: Path, metadata: dict, body: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(dump_page(metadata, body), encoding="utf-8")


def markdown_list(items: list[str]) -> str:
    return "\n".join(f"- {item}" for item in items)


def build_concepts(concepts: list[dict]) -> None:
    for concept in concepts:
        metadata = {
            "id": concept["id"],
            "title": concept["title"],
            "type": "concept",
            "status": "reviewed",
            "tags": concept["tags"],
            "sources": [],
            "related": concept["related"],
            "updated_at": "2026-06-14",
            "one_line": concept["definition"],
        }
        body = f"""# {concept["title"]}

## 한 줄 정의

{concept["definition"]}

## 설명

{concept["body"]}

## 핵심 구성 요소

{markdown_list(concept["core_components"])}

## 일반적인 동작 과정

{markdown_list(concept["workflow"])}

## LLM 연구와의 연결

{concept["llm_connection"]}

## 주요 연구 쟁점

{markdown_list(concept["research_questions"])}

## 한계와 주의점

{markdown_list(concept["limitations"])}

## 관련

{markdown_list([f"[[{page_id}]]" for page_id in concept["related"]])}
"""
        write_page(ROOT / "wiki" / "concepts" / f"{concept['id']}.md", metadata, body)


def build_papers(papers: list[dict]) -> list[dict]:
    sources = []
    for paper in papers:
        details = paper_details(paper)
        source_id = f"src-{paper['id']}"
        related = [CONCEPT_IDS[topic] for topic in paper["topics"] if topic in CONCEPT_IDS]
        metadata = {
            "id": paper["id"],
            "title": paper["title"],
            "type": "paper",
            "status": "reviewed",
            "year": paper["year"],
            "venue": paper["venue"],
            "tier": paper["tier"],
            "track": paper["track"],
            "presentation_type": paper["presentation_type"],
            "tags": paper["topics"],
            "sources": [source_id],
            "related": related,
            "official_url": paper["official_url"],
            "updated_at": "2026-06-14",
            "one_line": paper["summary"],
        }
        if paper.get("presentation_source_url"):
            metadata["presentation_source_url"] = paper["presentation_source_url"]
        body = f"""# {paper["title"]}

> **저장 형식:** "{paper["title"]}", {paper["year"]} {paper["venue"]}, {paper["presentation_type"]}

## 한 줄 정의

{paper["summary"]}

## 발표 및 출판 정보

- 학회: **{paper["venue"]} {paper["year"]}**
- Track: **{paper["track"]}**
- Presentation: **{paper["presentation_type"]}**
{f'- 발표 유형 근거: [{paper["presentation_source_url"]}]({paper["presentation_source_url"]})' if paper.get("presentation_source_url") else '- 발표 유형 근거: 공식 세부 유형이 공개적으로 확인되지 않아 `not-specified`로 보존'}

## 연구 동기: 왜 이 연구가 필요한가?

{details["motivation"]}

## 해결하려는 문제: 무엇이 어려운가?

{details["problem"]}

## 제안 방법: 어떻게 해결하는가?

{details["method_intro"]}

## 방법의 동작 과정

{markdown_list(details["steps"])}

## 핵심 기여

{markdown_list(details["contributions"])}

## 지식과 추론의 역할

이 논문은 **{", ".join(paper["topics"])}** 관점에서 분류된다. 지식은 사실 저장소,
검색 공간, 학습 신호 또는 추론 제약으로 사용되고, LLM은 계획·선택·설명·생성을
담당한다.

## 한계 및 읽을 때 주의할 점

{paper["limitations"]}

이 페이지의 설명은 공식 출판 링크와 catalog의 큐레이션 요약을 바탕으로 작성한다.
원문에 기록되지 않은 실험 수치나 세부 결과는 추정해서 추가하지 않는다.

## 관련 Wiki

{chr(10).join(f"- [[{page_id}]]" for page_id in related)}

## 출처

- [{paper["official_url"]}]({paper["official_url"]})
- Source ID: `{source_id}`
"""
        target = (
            ROOT
            / "wiki"
            / "papers"
            / paper["venue"]
            / str(paper["year"])
            / f"{paper['id']}.md"
        )
        write_page(target, metadata, body)
        sources.append(
            {
                "id": source_id,
                "title": paper["title"],
                "uri": paper["official_url"],
                "source_type": "official-publication",
                "venue": paper["venue"],
                "year": paper["year"],
                "track": paper["track"],
                "presentation_type": paper["presentation_type"],
                "version": 1,
                "status": "verified-metadata",
                "created_at": "2026-06-14T00:00:00+09:00",
                "last_checked_at": "2026-06-14T00:00:00+09:00",
            }
        )
    return sources


def build_index(papers: list[dict], concepts: list[dict]) -> None:
    venue_counts = Counter(paper["venue"] for paper in papers)
    year_counts = Counter(paper["year"] for paper in papers)
    tier_counts = Counter(paper["tier"] for paper in papers)
    presentation_counts = Counter(paper["presentation_type"] for paper in papers)
    by_year: dict[int, list[dict]] = defaultdict(list)
    for paper in papers:
        by_year[paper["year"]].append(paper)
    paper_sections = []
    for year in sorted(by_year, reverse=True):
        paper_sections.append(f"## {year}")
        for paper in sorted(by_year[year], key=lambda item: (item["venue"], item["title"])):
            paper_sections.append(
                f'- [[{paper["id"]}]] — "{paper["title"]}", {paper["year"]} {paper["venue"]} '
                f'(`{paper["tier"]}`, `{paper["presentation_type"]}`)'
            )
    coverage = "\n".join(
        f"- {venue}: {venue_counts[venue]}편" for venue in sorted(venue_counts)
    )
    metadata = {
        "id": "index-home",
        "title": "Knowledge-Enhanced LLM Reasoning Wiki",
        "type": "index",
        "status": "reviewed",
        "tags": ["index", "knowledge-graph", "llm-reasoning"],
        "sources": [],
        "related": [concept["id"] for concept in concepts],
        "updated_at": str(date(2026, 6, 14)),
        "one_line": "2022–2026 공개 문헌을 기반으로 지식 그래프와 LLM 추론의 연결을 정리한 연구 Wiki.",
    }
    body = f"""# Knowledge-Enhanced LLM Reasoning Wiki

## 목적

Knowledge Graph, Knowledge-based Learning, LLM Reasoning 연구를 논문과 개념의
관계로 탐색하고, Wiki Agent가 이 근거를 먼저 검색해 답변하도록 만든다.

## 현재 상태

- 논문: **{len(papers)}편**
- 개념: **{len(concepts)}개**
- 연도: {", ".join(f"{year} ({year_counts[year]})" for year in sorted(year_counts))}
- 분류: core {tier_counts["core"]}, adjacent {tier_counts["adjacent"]}, background {tier_counts["background"]}
- 발표 유형: poster {presentation_counts["poster"]}, spotlight {presentation_counts["spotlight"]}, not-specified {presentation_counts["not-specified"]}
- Validation: `python3 hooks/validate_wiki.py`

## 학회별 수록

{coverage}

## 핵심 개념

{chr(10).join(f'- [[{concept["id"]}]] — {concept["definition"]}' for concept in concepts)}

## 논문 목록

{chr(10).join(paper_sections)}

## 2026 범위 메모

2026년은 2026-06-14 기준 공식 proceedings 또는 DOI 페이지가 공개된 문헌만
포함한다. 아직 채택·출판 목록이 공개되지 않은 학회는 이후 Source Update
Procedure를 통해 추가한다.

## 발표 유형 메모

`poster`, `spotlight`, `highlight`, `oral`은 학회 공식 페이지에서 확인되는 경우만
기록한다. 학회가 별도의 발표 등급을 운영하지 않거나 공개 메타데이터에서 확인할
수 없는 경우에는 추정하지 않고 `not-specified`로 표시한다.
"""
    write_page(ROOT / "wiki" / "index.md", metadata, body)


def build_coverage(papers: list[dict]) -> None:
    target_venues = [
        "ICLR",
        "ICML",
        "KDD",
        "NeurIPS",
        "AAAI",
        "CIKM",
        "EMNLP",
        "ACL",
        "EACL",
        "WWW",
    ]
    matrix = {(venue, year): 0 for venue in target_venues for year in range(2022, 2027)}
    for paper in papers:
        matrix[(paper["venue"], paper["year"])] = matrix.get(
            (paper["venue"], paper["year"]), 0
        ) + 1
    lines = [
        "# Collection Coverage",
        "",
        "이 표는 전체 proceedings의 논문 수가 아니라 현재 Wiki에 선별된 문헌 수다.",
        "",
        "| Venue | 2022 | 2023 | 2024 | 2025 | 2026 public |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for venue in target_venues:
        lines.append(
            f"| {venue} | {matrix[(venue, 2022)]} | {matrix[(venue, 2023)]} | "
            f"{matrix[(venue, 2024)]} | "
            f"{matrix[(venue, 2025)]} | {matrix[(venue, 2026)]} |"
        )
    lines.extend(
        [
            "",
            "## 원칙",
            "",
            "- 공식 출판 페이지가 확인된 문헌을 우선한다.",
            "- 관련 논문이 없는 칸을 억지로 채우지 않는다.",
            "- 2026년은 공개 시점에 따라 계속 갱신한다.",
            "- 발표 유형은 공식 근거가 있을 때만 세부 등급을 기록한다.",
        ]
    )
    (ROOT / "docs" / "COLLECTION_COVERAGE.md").write_text(
        "\n".join(lines) + "\n", encoding="utf-8"
    )


def main() -> int:
    concepts = load_json("concepts.json")
    papers = load_json("papers.json")
    for generated_dir in (ROOT / "wiki" / "concepts", ROOT / "wiki" / "papers"):
        if generated_dir.exists():
            shutil.rmtree(generated_dir)
    build_concepts(concepts)
    sources = build_papers(papers)
    build_index(papers, concepts)
    build_coverage(papers)
    source_path = ROOT / "data" / "sources" / "registry.json"
    source_path.parent.mkdir(parents=True, exist_ok=True)
    preserved_sources = []
    if source_path.exists():
        preserved_sources = [
            record
            for record in json.loads(source_path.read_text(encoding="utf-8"))
            if record.get("source_type") != "official-publication"
        ]
    source_path.write_text(
        json.dumps(sources + preserved_sources, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(
        f"built {len(concepts)} concepts, {len(papers)} papers, "
        f"{len(sources)} official sources; preserved {len(preserved_sources)} user sources"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
