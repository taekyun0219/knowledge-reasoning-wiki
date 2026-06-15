---
id: "paper-2025-gnn-rag"
title: "GNN-RAG: Graph Neural Retrieval for Efficient Large Language Model Reasoning on Knowledge Graphs"
type: "paper"
status: "reviewed"
year: 2025
venue: "ACL"
tier: "core"
track: "Findings"
presentation_type: "not-specified"
tags: ["graph-rag", "kgqa", "knowledge-based-learning"]
sources: ["src-paper-2025-gnn-rag"]
related: ["concept-graph-rag", "concept-kgqa", "concept-knowledge-based-learning"]
official_url: "https://doi.org/10.18653/v1/2025.findings-acl.856"
updated_at: "2026-06-14"
one_line: "GNN이 KG에서 후보 근거를 효율적으로 검색하고 LLM이 최종 reasoning을 담당한다."
---

# GNN-RAG: Graph Neural Retrieval for Efficient Large Language Model Reasoning on Knowledge Graphs

> **저장 형식:** "GNN-RAG: Graph Neural Retrieval for Efficient Large Language Model Reasoning on Knowledge Graphs", 2025 ACL, not-specified

## 한 줄 정의

GNN이 KG에서 후보 근거를 효율적으로 검색하고 LLM이 최종 reasoning을 담당한다.

## 발표 및 출판 정보

- 학회: **ACL 2025**
- Track: **Findings**
- Presentation: **not-specified**
- 발표 유형 근거: 공식 세부 유형이 공개적으로 확인되지 않아 `not-specified`로 보존

## 연구 동기: 왜 이 연구가 필요한가?

이 연구의 출발점은 **독립적인 문서 유사도 검색은 여러 문서와 엔터티에 흩어진 연결 근거를 놓칠 수 있다**는 점이다. 동시에 자연어 질문과 KG의 엔터티·관계 표현 사이에는 형식과 의미의 차이가 있다. 따라서 이 논문은 다음과 같은 연구 목표를 설정한다: **GNN이 KG에서 후보 근거를 효율적으로 검색하고 LLM이 최종 reasoning을 담당한다.**

## 해결하려는 문제: 무엇이 어려운가?

핵심 문제는 **질문에 필요한 다단계 연결을 보존하면서 LLM의 context 크기에 맞는 근거만 가져와야 한다**는 것이다. 이 과정에서는 추가로 질문을 실행 가능한 관계 경로나 query로 바꾸고 multi-hop 답을 찾아야 한다. 즉, 단순히 답을 생성하는 것이 아니라 입력 지식에서 필요한 정보를 선택하고 그 선택이 최종 결과까지 어떻게 이어지는지를 다룬다.

## 제안 방법: 어떻게 해결하는가?

그래프 구조 처리에는 GNN, 자연어 추론에는 LLM을 배치하는 역할 분담을 제시한다. 구체적으로는 그래프 이웃, 경로, community 또는 하위 그래프를 검색해 생성 context로 제공한다. 여기에 엔터티 연결, 관계 선택, 경로 탐색, query 실행을 결합해 답을 찾는다는 설계를 결합해, 자유 생성만 사용하는 경우보다 검색 또는 추론 범위를 명시적으로 제한한다.

## 방법의 동작 과정

- **입력과 지식 준비:** 질문과 관련된 그래프 경로 또는 하위 그래프를 검색하고 중복 근거를 압축한다.
- **핵심 처리:** 질문 의도와 답 타입을 분석해 엔터티 및 관계 후보를 선택한다.
- **추론 및 선택:** 선택된 지식을 모델이 처리할 표현으로 변환하고 학습 또는 추론 단계에 주입한다.
- **출력과 검증:** 선택된 근거 또는 실행 결과를 바탕으로 답을 만들고 실패 가능성을 점검한다.

## 핵심 기여

- 그래프 구조 처리에는 GNN, 자연어 추론에는 LLM을 배치하는 역할 분담을 제시한다.
- **지식 측면:** 그래프 이웃, 경로, community 또는 하위 그래프를 검색해 생성 context로 제공한다.
- **추론 측면:** 엔터티 연결, 관계 선택, 경로 탐색, query 실행을 결합해 답을 찾는다.

## 지식과 추론의 역할

이 논문은 **graph-rag, kgqa, knowledge-based-learning** 관점에서 분류된다. 지식은 사실 저장소,
검색 공간, 학습 신호 또는 추론 제약으로 사용되고, LLM은 계획·선택·설명·생성을
담당한다.

## 한계 및 읽을 때 주의할 점

retrieval 모델의 학습 데이터와 새로운 relation 분포에 대한 일반화가 중요하다.

이 페이지의 설명은 공식 출판 링크와 catalog의 큐레이션 요약을 바탕으로 작성한다.
원문에 기록되지 않은 실험 수치나 세부 결과는 추정해서 추가하지 않는다.

## 관련 Wiki

- [[concept-graph-rag]]
- [[concept-kgqa]]
- [[concept-knowledge-based-learning]]

## 출처

- [https://doi.org/10.18653/v1/2025.findings-acl.856](https://doi.org/10.18653/v1/2025.findings-acl.856)
- Source ID: `src-paper-2025-gnn-rag`
