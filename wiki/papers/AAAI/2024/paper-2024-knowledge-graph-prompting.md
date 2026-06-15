---
id: "paper-2024-knowledge-graph-prompting"
title: "Knowledge Graph Prompting for Multi-Document Question Answering"
type: "paper"
status: "reviewed"
year: 2024
venue: "AAAI"
tier: "core"
track: "Main Proceedings"
presentation_type: "not-specified"
tags: ["graph-rag", "kgqa", "agentic-planning"]
sources: ["src-paper-2024-knowledge-graph-prompting"]
related: ["concept-graph-rag", "concept-kgqa", "concept-agentic-planning"]
official_url: "https://doi.org/10.1609/aaai.v38i17.29889"
updated_at: "2026-06-14"
one_line: "여러 문서의 passage와 구조를 그래프로 연결하고 graph traversal agent가 필요한 문맥을 수집한다."
---

# Knowledge Graph Prompting for Multi-Document Question Answering

> **저장 형식:** "Knowledge Graph Prompting for Multi-Document Question Answering", 2024 AAAI, not-specified

## 한 줄 정의

여러 문서의 passage와 구조를 그래프로 연결하고 graph traversal agent가 필요한 문맥을 수집한다.

## 발표 및 출판 정보

- 학회: **AAAI 2024**
- Track: **Main Proceedings**
- Presentation: **not-specified**
- 발표 유형 근거: 공식 세부 유형이 공개적으로 확인되지 않아 `not-specified`로 보존

## 연구 동기: 왜 이 연구가 필요한가?

이 연구의 출발점은 **독립적인 문서 유사도 검색은 여러 문서와 엔터티에 흩어진 연결 근거를 놓칠 수 있다**는 점이다. 동시에 자연어 질문과 KG의 엔터티·관계 표현 사이에는 형식과 의미의 차이가 있다. 따라서 이 논문은 다음과 같은 연구 목표를 설정한다: **여러 문서의 passage와 구조를 그래프로 연결하고 graph traversal agent가 필요한 문맥을 수집한다.**

## 해결하려는 문제: 무엇이 어려운가?

핵심 문제는 **질문에 필요한 다단계 연결을 보존하면서 LLM의 context 크기에 맞는 근거만 가져와야 한다**는 것이다. 이 과정에서는 추가로 질문을 실행 가능한 관계 경로나 query로 바꾸고 multi-hop 답을 찾아야 한다. 즉, 단순히 답을 생성하는 것이 아니라 입력 지식에서 필요한 정보를 선택하고 그 선택이 최종 결과까지 어떻게 이어지는지를 다룬다.

## 제안 방법: 어떻게 해결하는가?

multi-document QA의 문서 간 연결을 graph prompt와 traversal 문제로 변환한다. 구체적으로는 그래프 이웃, 경로, community 또는 하위 그래프를 검색해 생성 context로 제공한다. 여기에 엔터티 연결, 관계 선택, 경로 탐색, query 실행을 결합해 답을 찾는다는 설계를 결합해, 자유 생성만 사용하는 경우보다 검색 또는 추론 범위를 명시적으로 제한한다.

## 방법의 동작 과정

- **입력과 지식 준비:** 질문과 관련된 그래프 경로 또는 하위 그래프를 검색하고 중복 근거를 압축한다.
- **핵심 처리:** 질문 의도와 답 타입을 분석해 엔터티 및 관계 후보를 선택한다.
- **추론 및 선택:** 현재 근거의 충분성을 평가하고 다음 검색 또는 탐색 행동을 계획한다.
- **출력과 검증:** 선택된 근거 또는 실행 결과를 바탕으로 답을 만들고 실패 가능성을 점검한다.

## 핵심 기여

- multi-document QA의 문서 간 연결을 graph prompt와 traversal 문제로 변환한다.
- **지식 측면:** 그래프 이웃, 경로, community 또는 하위 그래프를 검색해 생성 context로 제공한다.
- **추론 측면:** 엔터티 연결, 관계 선택, 경로 탐색, query 실행을 결합해 답을 찾는다.

## 지식과 추론의 역할

이 논문은 **graph-rag, kgqa, agentic-planning** 관점에서 분류된다. 지식은 사실 저장소,
검색 공간, 학습 신호 또는 추론 제약으로 사용되고, LLM은 계획·선택·설명·생성을
담당한다.

## 한계 및 읽을 때 주의할 점

문서 그래프 구축 오류와 traversal 정책이 최종 답변에 직접 영향을 준다.

이 페이지의 설명은 공식 출판 링크와 catalog의 큐레이션 요약을 바탕으로 작성한다.
원문에 기록되지 않은 실험 수치나 세부 결과는 추정해서 추가하지 않는다.

## 관련 Wiki

- [[concept-graph-rag]]
- [[concept-kgqa]]
- [[concept-agentic-planning]]

## 출처

- [https://doi.org/10.1609/aaai.v38i17.29889](https://doi.org/10.1609/aaai.v38i17.29889)
- Source ID: `src-paper-2024-knowledge-graph-prompting`
