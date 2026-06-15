---
id: "paper-2024-think-on-graph"
title: "Think-on-Graph: Deep and Responsible Reasoning of Large Language Model on Knowledge Graph"
type: "paper"
status: "reviewed"
year: 2024
venue: "ICLR"
tier: "core"
track: "Main Conference"
presentation_type: "poster"
tags: ["knowledge-graph", "kgqa", "agentic-planning", "factuality"]
sources: ["src-paper-2024-think-on-graph"]
related: ["concept-knowledge-graph", "concept-kgqa", "concept-agentic-planning", "concept-factuality"]
official_url: "https://openreview.net/forum?id=nnVO1PvbTv"
updated_at: "2026-06-14"
one_line: "LLM Agent가 KG의 엔터티와 관계를 반복적으로 탐색하며 유망한 reasoning path를 선택한다."
presentation_source_url: "https://openreview.net/forum?id=nnVO1PvbTv"
---

# Think-on-Graph: Deep and Responsible Reasoning of Large Language Model on Knowledge Graph

> **저장 형식:** "Think-on-Graph: Deep and Responsible Reasoning of Large Language Model on Knowledge Graph", 2024 ICLR, poster

## 한 줄 정의

LLM Agent가 KG의 엔터티와 관계를 반복적으로 탐색하며 유망한 reasoning path를 선택한다.

## 발표 및 출판 정보

- 학회: **ICLR 2024**
- Track: **Main Conference**
- Presentation: **poster**
- 발표 유형 근거: [https://openreview.net/forum?id=nnVO1PvbTv](https://openreview.net/forum?id=nnVO1PvbTv)

## 연구 동기: 왜 이 연구가 필요한가?

이 연구의 출발점은 **LLM의 파라미터 기억만으로는 엔터티 사이의 명시적 관계와 출처를 안정적으로 추적하기 어렵다**는 점이다. 동시에 자연어 질문과 KG의 엔터티·관계 표현 사이에는 형식과 의미의 차이가 있다. 따라서 이 논문은 다음과 같은 연구 목표를 설정한다: **LLM Agent가 KG의 엔터티와 관계를 반복적으로 탐색하며 유망한 reasoning path를 선택한다.**

## 해결하려는 문제: 무엇이 어려운가?

핵심 문제는 **질문의 엔터티를 올바른 그래프 노드에 연결하고 필요한 관계 경로만 선택해야 한다**는 것이다. 이 과정에서는 추가로 질문을 실행 가능한 관계 경로나 query로 바꾸고 multi-hop 답을 찾아야 한다. 즉, 단순히 답을 생성하는 것이 아니라 입력 지식에서 필요한 정보를 선택하고 그 선택이 최종 결과까지 어떻게 이어지는지를 다룬다.

## 제안 방법: 어떻게 해결하는가?

LLM과 KG를 고정된 검색기가 아닌 상호작용하는 agent-knowledge 환경으로 연결한다. 구체적으로는 구조화된 엔터티, 관계, 하위 그래프를 모델의 입력 또는 탐색 공간으로 사용한다. 여기에 엔터티 연결, 관계 선택, 경로 탐색, query 실행을 결합해 답을 찾는다는 설계를 결합해, 자유 생성만 사용하는 경우보다 검색 또는 추론 범위를 명시적으로 제한한다.

## 방법의 동작 과정

- **입력과 지식 준비:** 질문의 엔터티를 KG에 연결하고 관련 관계와 하위 그래프를 구성한다.
- **핵심 처리:** 질문 의도와 답 타입을 분석해 엔터티 및 관계 후보를 선택한다.
- **추론 및 선택:** 현재 근거의 충분성을 평가하고 다음 검색 또는 탐색 행동을 계획한다.
- **출력과 검증:** 선택된 근거 또는 실행 결과를 바탕으로 답을 만들고 실패 가능성을 점검한다.

## 핵심 기여

- LLM과 KG를 고정된 검색기가 아닌 상호작용하는 agent-knowledge 환경으로 연결한다.
- **지식 측면:** 구조화된 엔터티, 관계, 하위 그래프를 모델의 입력 또는 탐색 공간으로 사용한다.
- **추론 측면:** 엔터티 연결, 관계 선택, 경로 탐색, query 실행을 결합해 답을 찾는다.

## 지식과 추론의 역할

이 논문은 **knowledge-graph, kgqa, agentic-planning, factuality** 관점에서 분류된다. 지식은 사실 저장소,
검색 공간, 학습 신호 또는 추론 제약으로 사용되고, LLM은 계획·선택·설명·생성을
담당한다.

## 한계 및 읽을 때 주의할 점

beam search의 relation 선택 오류와 대규모 KG 탐색 비용이 남는다.

이 페이지의 설명은 공식 출판 링크와 catalog의 큐레이션 요약을 바탕으로 작성한다.
원문에 기록되지 않은 실험 수치나 세부 결과는 추정해서 추가하지 않는다.

## 관련 Wiki

- [[concept-knowledge-graph]]
- [[concept-kgqa]]
- [[concept-agentic-planning]]
- [[concept-factuality]]

## 출처

- [https://openreview.net/forum?id=nnVO1PvbTv](https://openreview.net/forum?id=nnVO1PvbTv)
- Source ID: `src-paper-2024-think-on-graph`
