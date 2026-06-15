from __future__ import annotations

import os
import re
from typing import Any

from .repository import WikiRepository


SYSTEM_INSTRUCTIONS = """당신은 Knowledge-Enhanced LLM Reasoning Wiki의 질문 에이전트다.
제공된 WIKI EVIDENCE만 사용해 한국어로 답한다.
근거가 부족하면 명확히 부족하다고 말한다.
주장 뒤에 [page-id] 형식으로 Wiki 근거를 표시한다.
논문 제목, 학회, 연도, 수치를 만들어내지 않는다."""


class WikiAgent:
    def __init__(self, repository: WikiRepository):
        self.repository = repository

    def ask(self, question: str, limit: int = 6) -> dict[str, Any]:
        year_match = re.search(r"\b(202[2-6])\s*년?\b", question)
        year = int(year_match.group(1)) if year_match else None
        venue = next(
            (
                candidate
                for candidate in (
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
                )
                if re.search(rf"\b{re.escape(candidate)}\b", question, re.IGNORECASE)
            ),
            None,
        )
        results = self.repository.search(
            question, limit=limit, year=year, venue=venue
        )
        if not results:
            return {
                "mode": "local-grounded",
                "answer": "현재 Wiki에서 질문과 직접 연결되는 근거를 찾지 못했습니다. 새로운 Source를 추가하거나 질문의 핵심 용어를 더 구체적으로 입력해 주세요.",
                "evidence": [],
            }
        api_key = os.getenv("OPENAI_API_KEY", "").strip()
        if api_key:
            generated = self._ask_openai(question, results)
            if generated:
                return generated
        return self._ask_local(question, results)

    def _ask_openai(self, question: str, results: list[Any]) -> dict[str, Any] | None:
        try:
            from openai import OpenAI
        except ImportError:
            return None
        evidence_text = "\n\n".join(
            f"[{item.page.id}] {item.page.title}\n"
            f"metadata={item.page.metadata}\n{item.page.body[:3500]}"
            for item in results
        )
        client = OpenAI()
        try:
            response = client.responses.create(
                model=os.getenv("OPENAI_MODEL", "gpt-5-mini"),
                instructions=SYSTEM_INSTRUCTIONS,
                input=f"질문:\n{question}\n\nWIKI EVIDENCE:\n{evidence_text}",
            )
        except Exception:
            return None
        answer = getattr(response, "output_text", "").strip()
        if not answer:
            return None
        return {
            "mode": "openai-responses",
            "answer": answer,
            "evidence": [item.to_dict() for item in results],
        }

    def _ask_local(self, question: str, results: list[Any]) -> dict[str, Any]:
        top = results[:4]
        paper_results = [item for item in top if item.page.type == "paper"]
        concept_results = [item for item in top if item.page.type == "concept"]
        lines = [
            f"**질문 요약:** {question}",
            "",
            "현재 Wiki 근거를 기준으로 보면, 이 주제는 다음 흐름으로 설명할 수 있습니다.",
        ]
        if concept_results:
            lines.append("")
            for item in concept_results[:2]:
                definition = str(item.page.metadata.get("one_line", item.snippet))
                lines.append(f"- **{item.page.title}**: {definition} [{item.page.id}]")
        if paper_results:
            lines.extend(["", "**관련 연구:**"])
            for item in paper_results:
                one_line = str(item.page.metadata.get("one_line", item.snippet))
                venue = item.page.metadata.get("venue", "")
                year = item.page.metadata.get("year", "")
                lines.append(
                    f"- \"{item.page.title}\", {year} {venue}: {one_line} [{item.page.id}]"
                )
        lines.extend(
            [
                "",
                "이 답변은 API 키가 없는 **local-grounded 모드**에서 검색된 Wiki 문장을 조합한 것입니다. 생성형 비교·종합이 필요하면 `OPENAI_API_KEY`를 설정할 수 있습니다.",
            ]
        )
        return {
            "mode": "local-grounded",
            "answer": "\n".join(lines),
            "evidence": [item.to_dict() for item in top],
        }
