---
id: "paper-2024-www-local-global-knowledge"
title: "Unifying Local and Global Knowledge: Empowering Large Language Models as Political Experts with Knowledge Graphs"
type: "paper"
status: "reviewed"
year: 2024
venue: "WWW"
tier: "core"
track: "Main Research"
presentation_type: "not-specified"
tags: ["knowledge-graph", "knowledge-based-learning", "factuality"]
sources: ["src-paper-2024-www-local-global-knowledge"]
related: ["concept-knowledge-graph", "concept-knowledge-based-learning", "concept-factuality"]
official_url: "https://doi.org/10.1145/3589334.3645616"
updated_at: "2026-06-14"
one_line: "정치 도메인의 local evidence와 global KG를 결합해 LLM의 전문 질의응답을 지원한다."
---

# Unifying Local and Global Knowledge: Empowering Large Language Models as Political Experts with Knowledge Graphs

> **저장 형식:** "Unifying Local and Global Knowledge: Empowering Large Language Models as Political Experts with Knowledge Graphs", 2024 WWW, not-specified

## 한 줄 정의

정치 도메인의 local evidence와 global KG를 결합해 LLM의 전문 질의응답을 지원한다.

## 발표 및 출판 정보

- 학회: **WWW 2024**
- Track: **Main Research**
- Presentation: **not-specified**
- 발표 유형 근거: 공식 세부 유형이 공개적으로 확인되지 않아 `not-specified`로 보존

## 연구 동기: 왜 이 연구가 필요한가?

이 연구의 출발점은 **LLM의 파라미터 기억만으로는 엔터티 사이의 명시적 관계와 출처를 안정적으로 추적하기 어렵다**는 점이다. 동시에 모델이 데이터에서 암묵적으로 학습한 지식은 최신성, 수정 가능성, 출처 측면에서 한계가 있다. 따라서 이 논문은 다음과 같은 연구 목표를 설정한다: **정치 도메인의 local evidence와 global KG를 결합해 LLM의 전문 질의응답을 지원한다.**

## 해결하려는 문제: 무엇이 어려운가?

핵심 문제는 **질문의 엔터티를 올바른 그래프 노드에 연결하고 필요한 관계 경로만 선택해야 한다**는 것이다. 이 과정에서는 추가로 외부 지식과 언어모델 표현을 정렬하면서 기존 언어 능력을 보존해야 한다. 즉, 단순히 답을 생성하는 것이 아니라 입력 지식에서 필요한 정보를 선택하고 그 선택이 최종 결과까지 어떻게 이어지는지를 다룬다.

## 제안 방법: 어떻게 해결하는가?

도메인별 세부 근거와 전역 관계 구조를 함께 공급하는 knowledge-enhanced LLM 구성을 제안한다. 구체적으로는 구조화된 엔터티, 관계, 하위 그래프를 모델의 입력 또는 탐색 공간으로 사용한다. 여기에 외부 지식을 context, 학습 신호, adapter 또는 구조 제약으로 모델에 주입한다는 설계를 결합해, 자유 생성만 사용하는 경우보다 검색 또는 추론 범위를 명시적으로 제한한다.

## 방법의 동작 과정

- **입력과 지식 준비:** 질문의 엔터티를 KG에 연결하고 관련 관계와 하위 그래프를 구성한다.
- **핵심 처리:** 선택된 지식을 모델이 처리할 표현으로 변환하고 학습 또는 추론 단계에 주입한다.
- **추론 및 선택:** 후보 답과 근거의 일치 여부를 검증하고 확인되지 않은 내용을 제거한다.
- **출력과 검증:** 선택된 근거 또는 실행 결과를 바탕으로 답을 만들고 실패 가능성을 점검한다.

## 핵심 기여

- 도메인별 세부 근거와 전역 관계 구조를 함께 공급하는 knowledge-enhanced LLM 구성을 제안한다.
- **지식 측면:** 구조화된 엔터티, 관계, 하위 그래프를 모델의 입력 또는 탐색 공간으로 사용한다.
- **추론 측면:** 외부 지식을 context, 학습 신호, adapter 또는 구조 제약으로 모델에 주입한다.

## 지식과 추론의 역할

이 논문은 **knowledge-graph, knowledge-based-learning, factuality** 관점에서 분류된다. 지식은 사실 저장소,
검색 공간, 학습 신호 또는 추론 제약으로 사용되고, LLM은 계획·선택·설명·생성을
담당한다.

## 한계 및 읽을 때 주의할 점

특정 정치 데이터와 KG의 최신성·편향에 결과가 의존할 수 있다.

이 페이지의 설명은 공식 출판 링크와 catalog의 큐레이션 요약을 바탕으로 작성한다.
원문에 기록되지 않은 실험 수치나 세부 결과는 추정해서 추가하지 않는다.

## 관련 Wiki

- [[concept-knowledge-graph]]
- [[concept-knowledge-based-learning]]
- [[concept-factuality]]

## 출처

- [https://doi.org/10.1145/3589334.3645616](https://doi.org/10.1145/3589334.3645616)
- Source ID: `src-paper-2024-www-local-global-knowledge`
