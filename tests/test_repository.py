from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from krwiki.agent import WikiAgent
from krwiki.repository import WikiRepository
from krwiki.source_registry import SourceRegistry


ROOT = Path(__file__).resolve().parents[1]


class RepositoryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.repository = WikiRepository(ROOT)

    def test_catalog_has_expected_scope(self) -> None:
        papers = self.repository.list_pages(page_type="paper")
        self.assertEqual(len(papers), 67)
        self.assertEqual(
            {page.metadata["year"] for page in papers},
            {2022, 2023, 2024, 2025, 2026},
        )
        self.assertEqual(
            {page.metadata["venue"] for page in papers},
            {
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
            },
        )
        self.assertTrue(all(page.metadata["presentation_type"] for page in papers))
        self.assertTrue(
            any(page.metadata["presentation_type"] == "spotlight" for page in papers)
        )

    def test_search_and_graph(self) -> None:
        results = self.repository.search("knowledge graph reasoning")
        self.assertTrue(results)
        graph = self.repository.graph()
        self.assertEqual(len(graph["nodes"]), 78)
        self.assertTrue(graph["edges"])

    def test_concepts_have_detailed_research_sections(self) -> None:
        concepts = self.repository.list_pages(page_type="concept")
        self.assertEqual(len(concepts), 10)
        required_sections = {
            "## 설명",
            "## 핵심 구성 요소",
            "## 일반적인 동작 과정",
            "## LLM 연구와의 연결",
            "## 주요 연구 쟁점",
            "## 한계와 주의점",
        }
        for concept in concepts:
            self.assertGreater(len(concept.body), 1200, concept.id)
            for section in required_sections:
                self.assertIn(section, concept.body, concept.id)

    def test_papers_explain_motivation_problem_and_method(self) -> None:
        papers = self.repository.list_pages(page_type="paper")
        required_sections = {
            "## 연구 동기: 왜 이 연구가 필요한가?",
            "## 해결하려는 문제: 무엇이 어려운가?",
            "## 제안 방법: 어떻게 해결하는가?",
            "## 방법의 동작 과정",
            "## 핵심 기여",
            "## 한계 및 읽을 때 주의할 점",
        }
        generic_problem = (
            "LLM이 구조화된 지식 또는 복합 추론 문제를 다룰 때 발생하는 검색 오류"
        )
        for paper in papers:
            self.assertGreater(len(paper.body), 1800, paper.id)
            self.assertNotIn(generic_problem, paper.body, paper.id)
            for section in required_sections:
                self.assertIn(section, paper.body, paper.id)

    def test_presentation_filter(self) -> None:
        spotlights = self.repository.list_pages(
            page_type="paper", presentation_type="spotlight"
        )
        self.assertEqual(len(spotlights), 1)
        self.assertEqual(spotlights[0].id, "paper-2022-iclr-greaselm")

    def test_validation(self) -> None:
        result = self.repository.validate()
        self.assertTrue(result["ok"], result["errors"])
        self.assertEqual(result["source_count"], 67)

    def test_local_agent_returns_evidence(self) -> None:
        result = WikiAgent(self.repository)._ask_local(
            "KGQA 연구를 알려줘",
            self.repository.search("KGQA", limit=4),
        )
        self.assertEqual(result["mode"], "local-grounded")
        self.assertTrue(result["evidence"])
        self.assertIn("[", result["answer"])

    def test_agent_applies_year_filter(self) -> None:
        result = WikiAgent(self.repository).ask("2025년 KGQA 연구 흐름")
        self.assertTrue(result["evidence"])
        self.assertTrue(all(item["year"] == 2025 for item in result["evidence"]))

    def test_agent_supports_2022_and_www(self) -> None:
        result = WikiAgent(self.repository).ask("2022년 WWW knowledge graph 논문")
        self.assertTrue(result["evidence"])
        self.assertTrue(
            all(
                item["year"] == 2022 and item["venue"] == "WWW"
                for item in result["evidence"]
            )
        )

    def test_korean_particle_normalization(self) -> None:
        results = self.repository.search("GraphRAG와")
        self.assertTrue(results)
        self.assertTrue(any(item.page.id == "concept-graph-rag" for item in results))


class SourceRegistryTests(unittest.TestCase):
    def test_local_source_version_history(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            raw = root / "raw"
            raw.mkdir()
            note = raw / "note.md"
            note.write_text("version one", encoding="utf-8")
            registry = SourceRegistry(root)
            first = registry.register(
                title="Note", uri="local://note", local_path="raw/note.md"
            )
            note.write_text("version two", encoding="utf-8")
            second = registry.register(
                title="Note", uri="local://note", local_path="raw/note.md"
            )
            self.assertEqual(first["version"], 1)
            self.assertEqual(second["version"], 2)
            self.assertEqual(second["status"], "updated")
            self.assertEqual(len(second["versions"]), 1)


if __name__ == "__main__":
    unittest.main()
