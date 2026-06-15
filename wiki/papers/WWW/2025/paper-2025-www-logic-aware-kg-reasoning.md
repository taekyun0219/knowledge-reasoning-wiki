---
id: "paper-2025-www-logic-aware-kg-reasoning"
title: "Logic-Aware Knowledge Graph Reasoning for Structural Sparsity under Large Language Model Supervision"
type: "paper"
status: "reviewed"
year: 2025
venue: "WWW"
tier: "core"
track: "Main Research"
presentation_type: "not-specified"
tags: ["neuro-symbolic-reasoning", "knowledge-graph", "knowledge-based-learning"]
sources: ["src-paper-2025-www-logic-aware-kg-reasoning"]
related: ["concept-neuro-symbolic-reasoning", "concept-knowledge-graph", "concept-knowledge-based-learning"]
official_url: "https://doi.org/10.1145/3696410.3714685"
updated_at: "2026-06-14"
one_line: "희소 KG의 구조 학습에 논리 패턴과 LLM supervision을 함께 사용한다."
---

# Logic-Aware Knowledge Graph Reasoning for Structural Sparsity under Large Language Model Supervision

> **저장 형식:** "Logic-Aware Knowledge Graph Reasoning for Structural Sparsity under Large Language Model Supervision", 2025 WWW, not-specified

## 한 줄 정의

희소 KG의 구조 학습에 논리 패턴과 LLM supervision을 함께 사용한다.

## 발표 및 출판 정보

- 학회: **WWW 2025**
- Track: **Main Research**
- Presentation: **not-specified**
- 발표 유형 근거: 공식 세부 유형이 공개적으로 확인되지 않아 `not-specified`로 보존

## 연구 동기: 왜 이 연구가 필요한가?

이 연구의 출발점은 **LLM의 유연한 생성 능력만으로는 규칙 준수와 proof의 정확성을 보장하기 어렵다**는 점이다. 동시에 LLM의 파라미터 기억만으로는 엔터티 사이의 명시적 관계와 출처를 안정적으로 추적하기 어렵다. 따라서 이 논문은 다음과 같은 연구 목표를 설정한다: **희소 KG의 구조 학습에 논리 패턴과 LLM supervision을 함께 사용한다.**

## 해결하려는 문제: 무엇이 어려운가?

핵심 문제는 **자연어 표현을 실행 가능한 symbol과 규칙으로 연결하고 결과를 검증해야 한다**는 것이다. 이 과정에서는 추가로 질문의 엔터티를 올바른 그래프 노드에 연결하고 필요한 관계 경로만 선택해야 한다. 즉, 단순히 답을 생성하는 것이 아니라 입력 지식에서 필요한 정보를 선택하고 그 선택이 최종 결과까지 어떻게 이어지는지를 다룬다.

## 제안 방법: 어떻게 해결하는가?

구조 신호가 부족한 상황에서 LLM의 semantic knowledge를 논리 제약과 결합한다. 구체적으로는 신경 모델의 표현과 symbolic rule, solver 또는 실행기를 결합한다. 여기에 구조화된 엔터티, 관계, 하위 그래프를 모델의 입력 또는 탐색 공간으로 사용한다는 설계를 결합해, 자유 생성만 사용하는 경우보다 검색 또는 추론 범위를 명시적으로 제한한다.

## 방법의 동작 과정

- **입력과 지식 준비:** 언어 입력을 규칙이나 프로그램 형태로 변환하고 symbolic 실행 결과를 확인한다.
- **핵심 처리:** 질문의 엔터티를 KG에 연결하고 관련 관계와 하위 그래프를 구성한다.
- **추론 및 선택:** 선택된 지식을 모델이 처리할 표현으로 변환하고 학습 또는 추론 단계에 주입한다.
- **출력과 검증:** 선택된 근거 또는 실행 결과를 바탕으로 답을 만들고 실패 가능성을 점검한다.

## 핵심 기여

- 구조 신호가 부족한 상황에서 LLM의 semantic knowledge를 논리 제약과 결합한다.
- **지식 측면:** 신경 모델의 표현과 symbolic rule, solver 또는 실행기를 결합한다.
- **추론 측면:** 구조화된 엔터티, 관계, 하위 그래프를 모델의 입력 또는 탐색 공간으로 사용한다.

## 지식과 추론의 역할

이 논문은 **neuro-symbolic-reasoning, knowledge-graph, knowledge-based-learning** 관점에서 분류된다. 지식은 사실 저장소,
검색 공간, 학습 신호 또는 추론 제약으로 사용되고, LLM은 계획·선택·설명·생성을
담당한다.

## 한계 및 읽을 때 주의할 점

LLM supervision의 오류가 pseudo-label과 graph reasoning에 유입될 수 있다.

이 페이지의 설명은 공식 출판 링크와 catalog의 큐레이션 요약을 바탕으로 작성한다.
원문에 기록되지 않은 실험 수치나 세부 결과는 추정해서 추가하지 않는다.

## 관련 Wiki

- [[concept-neuro-symbolic-reasoning]]
- [[concept-knowledge-graph]]
- [[concept-knowledge-based-learning]]

## 출처

- [https://doi.org/10.1145/3696410.3714685](https://doi.org/10.1145/3696410.3714685)
- Source ID: `src-paper-2025-www-logic-aware-kg-reasoning`
