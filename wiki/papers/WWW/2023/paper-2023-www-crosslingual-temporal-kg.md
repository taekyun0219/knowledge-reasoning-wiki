---
id: "paper-2023-www-crosslingual-temporal-kg"
title: "Mutually-paced Knowledge Distillation for Cross-lingual Temporal Knowledge Graph Reasoning"
type: "paper"
status: "reviewed"
year: 2023
venue: "WWW"
tier: "adjacent"
track: "Main Research"
presentation_type: "not-specified"
tags: ["temporal-knowledge-graph", "knowledge-based-learning"]
sources: ["src-paper-2023-www-crosslingual-temporal-kg"]
related: ["concept-temporal-kg", "concept-knowledge-based-learning"]
official_url: "https://doi.org/10.1145/3543507.3583407"
updated_at: "2026-06-14"
one_line: "언어별 temporal KG 사이에서 난이도에 맞춘 상호 knowledge distillation을 수행한다."
---

# Mutually-paced Knowledge Distillation for Cross-lingual Temporal Knowledge Graph Reasoning

> **저장 형식:** "Mutually-paced Knowledge Distillation for Cross-lingual Temporal Knowledge Graph Reasoning", 2023 WWW, not-specified

## 한 줄 정의

언어별 temporal KG 사이에서 난이도에 맞춘 상호 knowledge distillation을 수행한다.

## 발표 및 출판 정보

- 학회: **WWW 2023**
- Track: **Main Research**
- Presentation: **not-specified**
- 발표 유형 근거: 공식 세부 유형이 공개적으로 확인되지 않아 `not-specified`로 보존

## 연구 동기: 왜 이 연구가 필요한가?

이 연구의 출발점은 **소속, 사건, 상태 같은 사실은 시간에 따라 변하므로 정적인 KG만으로는 시점별 정답을 구분하기 어렵다**는 점이다. 동시에 모델이 데이터에서 암묵적으로 학습한 지식은 최신성, 수정 가능성, 출처 측면에서 한계가 있다. 따라서 이 논문은 다음과 같은 연구 목표를 설정한다: **언어별 temporal KG 사이에서 난이도에 맞춘 상호 knowledge distillation을 수행한다.**

## 해결하려는 문제: 무엇이 어려운가?

핵심 문제는 **질문의 시점과 사건 순서를 반영해 그때 유효한 사실 또는 미래 후보를 판단해야 한다**는 것이다. 이 과정에서는 추가로 외부 지식과 언어모델 표현을 정렬하면서 기존 언어 능력을 보존해야 한다. 즉, 단순히 답을 생성하는 것이 아니라 입력 지식에서 필요한 정보를 선택하고 그 선택이 최종 결과까지 어떻게 이어지는지를 다룬다.

## 제안 방법: 어떻게 해결하는가?

다국어·시간 지식의 불균형을 고려한 구조적 지식 전이 방법을 제시한다. 구체적으로는 timestamp, 사건 이력, 시간 인식 표현을 관계 추론에 함께 사용한다. 여기에 외부 지식을 context, 학습 신호, adapter 또는 구조 제약으로 모델에 주입한다는 설계를 결합해, 자유 생성만 사용하는 경우보다 검색 또는 추론 범위를 명시적으로 제한한다.

## 방법의 동작 과정

- **입력과 지식 준비:** 질문의 시간 조건과 관련 사건 이력을 정렬해 유효한 후보만 남긴다.
- **핵심 처리:** 선택된 지식을 모델이 처리할 표현으로 변환하고 학습 또는 추론 단계에 주입한다.
- **추론 및 선택:** 선택된 지식을 모델이 처리할 표현으로 변환하고 학습 또는 추론 단계에 주입한다.
- **출력과 검증:** 선택된 근거 또는 실행 결과를 바탕으로 답을 만들고 실패 가능성을 점검한다.

## 핵심 기여

- 다국어·시간 지식의 불균형을 고려한 구조적 지식 전이 방법을 제시한다.
- **지식 측면:** timestamp, 사건 이력, 시간 인식 표현을 관계 추론에 함께 사용한다.
- **추론 측면:** 외부 지식을 context, 학습 신호, adapter 또는 구조 제약으로 모델에 주입한다.

## 지식과 추론의 역할

이 논문은 **temporal-knowledge-graph, knowledge-based-learning** 관점에서 분류된다. 지식은 사실 저장소,
검색 공간, 학습 신호 또는 추론 제약으로 사용되고, LLM은 계획·선택·설명·생성을
담당한다.

## 한계 및 읽을 때 주의할 점

LLM 기반 설명이나 자유 형식 질문 답변은 직접 지원하지 않는다.

이 페이지의 설명은 공식 출판 링크와 catalog의 큐레이션 요약을 바탕으로 작성한다.
원문에 기록되지 않은 실험 수치나 세부 결과는 추정해서 추가하지 않는다.

## 관련 Wiki

- [[concept-temporal-kg]]
- [[concept-knowledge-based-learning]]

## 출처

- [https://doi.org/10.1145/3543507.3583407](https://doi.org/10.1145/3543507.3583407)
- Source ID: `src-paper-2023-www-crosslingual-temporal-kg`
