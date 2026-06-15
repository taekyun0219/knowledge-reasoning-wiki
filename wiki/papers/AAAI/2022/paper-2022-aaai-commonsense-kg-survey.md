---
id: "paper-2022-aaai-commonsense-kg-survey"
title: "Commonsense Knowledge Reasoning and Generation with Pre-trained Language Models: A Survey"
type: "paper"
status: "reviewed"
year: 2022
venue: "AAAI"
tier: "background"
track: "Main Proceedings"
presentation_type: "not-specified"
tags: ["knowledge-based-learning", "llm-reasoning", "knowledge-graph"]
sources: ["src-paper-2022-aaai-commonsense-kg-survey"]
related: ["concept-knowledge-based-learning", "concept-llm-reasoning", "concept-knowledge-graph"]
official_url: "https://doi.org/10.1609/aaai.v36i11.21496"
updated_at: "2026-06-14"
one_line: "사전학습 언어모델을 이용한 commonsense knowledge reasoning과 generation 연구를 체계화한다."
---

# Commonsense Knowledge Reasoning and Generation with Pre-trained Language Models: A Survey

> **저장 형식:** "Commonsense Knowledge Reasoning and Generation with Pre-trained Language Models: A Survey", 2022 AAAI, not-specified

## 한 줄 정의

사전학습 언어모델을 이용한 commonsense knowledge reasoning과 generation 연구를 체계화한다.

## 발표 및 출판 정보

- 학회: **AAAI 2022**
- Track: **Main Proceedings**
- Presentation: **not-specified**
- 발표 유형 근거: 공식 세부 유형이 공개적으로 확인되지 않아 `not-specified`로 보존

## 연구 동기: 왜 이 연구가 필요한가?

이 연구의 출발점은 **모델이 데이터에서 암묵적으로 학습한 지식은 최신성, 수정 가능성, 출처 측면에서 한계가 있다**는 점이다. 동시에 한 번의 응답 생성만으로는 다단계 조건과 중간 판단이 필요한 문제에서 오류가 누적되기 쉽다. 따라서 이 논문은 다음과 같은 연구 목표를 설정한다: **사전학습 언어모델을 이용한 commonsense knowledge reasoning과 generation 연구를 체계화한다.**

## 해결하려는 문제: 무엇이 어려운가?

핵심 문제는 **외부 지식과 언어모델 표현을 정렬하면서 기존 언어 능력을 보존해야 한다**는 것이다. 이 과정에서는 추가로 복합 문제를 하위 단계로 나누고 타당한 중간 추론 경로를 선택해야 한다. 즉, 단순히 답을 생성하는 것이 아니라 입력 지식에서 필요한 정보를 선택하고 그 선택이 최종 결과까지 어떻게 이어지는지를 다룬다.

## 제안 방법: 어떻게 해결하는가?

이 문헌은 새로운 단일 모델을 제안하기보다 관련 연구를 수집하고 비교하는 survey 또는 연구 지도에 가깝다. 구조화 지식과 언어모델의 결합 문제, 평가 방식, 연구 공백을 초기 관점에서 정리한다. 서로 다른 접근을 지식 표현, 추론 방식, 학습 신호, 평가 기준의 관점에서 배치해 연구 흐름과 남은 공백을 파악하게 한다.

## 방법의 동작 과정

- **범위 설정:** 다룰 지식 표현, 추론 문제, 모델 계열과 평가 범위를 정의한다.
- **방법 분류:** 기존 연구를 공통 기준에 따라 묶고 접근별 가정과 장점을 비교한다.
- **평가 비교:** 사용 데이터, 평가 지표, 적용 범위가 다른 결과를 같은 관점에서 해석한다.
- **연구 공백 도출:** 아직 충분히 검증되지 않은 조합과 후속 연구 질문을 정리한다.

## 핵심 기여

- 구조화 지식과 언어모델의 결합 문제, 평가 방식, 연구 공백을 초기 관점에서 정리한다.
- **지식 측면:** 외부 지식을 context, 학습 신호, adapter 또는 구조 제약으로 모델에 주입한다.
- **추론 측면:** 중간 추론 상태, 계획, 후보 경로 또는 검증 단계를 명시적으로 사용한다.

## 지식과 추론의 역할

이 논문은 **knowledge-based-learning, llm-reasoning, knowledge-graph** 관점에서 분류된다. 지식은 사실 저장소,
검색 공간, 학습 신호 또는 추론 제약으로 사용되고, LLM은 계획·선택·설명·생성을
담당한다.

## 한계 및 읽을 때 주의할 점

2022년 이후 등장한 instruction-tuned LLM과 agentic KG reasoning은 포함하지 못한다.

이 페이지의 설명은 공식 출판 링크와 catalog의 큐레이션 요약을 바탕으로 작성한다.
원문에 기록되지 않은 실험 수치나 세부 결과는 추정해서 추가하지 않는다.

## 관련 Wiki

- [[concept-knowledge-based-learning]]
- [[concept-llm-reasoning]]
- [[concept-knowledge-graph]]

## 출처

- [https://doi.org/10.1609/aaai.v36i11.21496](https://doi.org/10.1609/aaai.v36i11.21496)
- Source ID: `src-paper-2022-aaai-commonsense-kg-survey`
