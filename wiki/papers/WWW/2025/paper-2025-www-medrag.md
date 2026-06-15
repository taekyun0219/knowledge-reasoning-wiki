---
id: "paper-2025-www-medrag"
title: "MedRAG: Enhancing Retrieval-augmented Generation with Knowledge Graph-Elicited Reasoning for Healthcare Copilot"
type: "paper"
status: "reviewed"
year: 2025
venue: "WWW"
tier: "core"
track: "Main Research"
presentation_type: "not-specified"
tags: ["graph-rag", "knowledge-graph", "factuality", "llm-reasoning"]
sources: ["src-paper-2025-www-medrag"]
related: ["concept-graph-rag", "concept-knowledge-graph", "concept-factuality", "concept-llm-reasoning"]
official_url: "https://doi.org/10.1145/3696410.3714782"
updated_at: "2026-06-14"
one_line: "의료 KG가 유도하는 reasoning을 retrieval-augmented generation에 결합한다."
---

# MedRAG: Enhancing Retrieval-augmented Generation with Knowledge Graph-Elicited Reasoning for Healthcare Copilot

> **저장 형식:** "MedRAG: Enhancing Retrieval-augmented Generation with Knowledge Graph-Elicited Reasoning for Healthcare Copilot", 2025 WWW, not-specified

## 한 줄 정의

의료 KG가 유도하는 reasoning을 retrieval-augmented generation에 결합한다.

## 발표 및 출판 정보

- 학회: **WWW 2025**
- Track: **Main Research**
- Presentation: **not-specified**
- 발표 유형 근거: 공식 세부 유형이 공개적으로 확인되지 않아 `not-specified`로 보존

## 연구 동기: 왜 이 연구가 필요한가?

이 연구의 출발점은 **독립적인 문서 유사도 검색은 여러 문서와 엔터티에 흩어진 연결 근거를 놓칠 수 있다**는 점이다. 동시에 LLM의 파라미터 기억만으로는 엔터티 사이의 명시적 관계와 출처를 안정적으로 추적하기 어렵다. 따라서 이 논문은 다음과 같은 연구 목표를 설정한다: **의료 KG가 유도하는 reasoning을 retrieval-augmented generation에 결합한다.**

## 해결하려는 문제: 무엇이 어려운가?

핵심 문제는 **질문에 필요한 다단계 연결을 보존하면서 LLM의 context 크기에 맞는 근거만 가져와야 한다**는 것이다. 이 과정에서는 추가로 질문의 엔터티를 올바른 그래프 노드에 연결하고 필요한 관계 경로만 선택해야 한다. 즉, 단순히 답을 생성하는 것이 아니라 입력 지식에서 필요한 정보를 선택하고 그 선택이 최종 결과까지 어떻게 이어지는지를 다룬다.

## 제안 방법: 어떻게 해결하는가?

문서 검색과 의료 개념 관계를 함께 사용해 healthcare copilot의 근거 연결을 강화한다. 구체적으로는 그래프 이웃, 경로, community 또는 하위 그래프를 검색해 생성 context로 제공한다. 여기에 구조화된 엔터티, 관계, 하위 그래프를 모델의 입력 또는 탐색 공간으로 사용한다는 설계를 결합해, 자유 생성만 사용하는 경우보다 검색 또는 추론 범위를 명시적으로 제한한다.

## 방법의 동작 과정

- **입력과 지식 준비:** 질문과 관련된 그래프 경로 또는 하위 그래프를 검색하고 중복 근거를 압축한다.
- **핵심 처리:** 질문의 엔터티를 KG에 연결하고 관련 관계와 하위 그래프를 구성한다.
- **추론 및 선택:** 후보 답과 근거의 일치 여부를 검증하고 확인되지 않은 내용을 제거한다.
- **출력과 검증:** 선택된 근거 또는 실행 결과를 바탕으로 답을 만들고 실패 가능성을 점검한다.

## 핵심 기여

- 문서 검색과 의료 개념 관계를 함께 사용해 healthcare copilot의 근거 연결을 강화한다.
- **지식 측면:** 그래프 이웃, 경로, community 또는 하위 그래프를 검색해 생성 context로 제공한다.
- **추론 측면:** 구조화된 엔터티, 관계, 하위 그래프를 모델의 입력 또는 탐색 공간으로 사용한다.

## 지식과 추론의 역할

이 논문은 **graph-rag, knowledge-graph, factuality, llm-reasoning** 관점에서 분류된다. 지식은 사실 저장소,
검색 공간, 학습 신호 또는 추론 제약으로 사용되고, LLM은 계획·선택·설명·생성을
담당한다.

## 한계 및 읽을 때 주의할 점

의료 KG의 누락과 오류, 임상 배치에서의 안전성 검증 문제가 남는다.

이 페이지의 설명은 공식 출판 링크와 catalog의 큐레이션 요약을 바탕으로 작성한다.
원문에 기록되지 않은 실험 수치나 세부 결과는 추정해서 추가하지 않는다.

## 관련 Wiki

- [[concept-graph-rag]]
- [[concept-knowledge-graph]]
- [[concept-factuality]]
- [[concept-llm-reasoning]]

## 출처

- [https://doi.org/10.1145/3696410.3714782](https://doi.org/10.1145/3696410.3714782)
- Source ID: `src-paper-2025-www-medrag`
