---
id: "paper-2024-kg-retrofitting"
title: "Mitigating Large Language Model Hallucinations via Autonomous Knowledge Graph-Based Retrofitting"
type: "paper"
status: "reviewed"
year: 2024
venue: "AAAI"
tier: "core"
track: "Main Proceedings"
presentation_type: "not-specified"
tags: ["knowledge-graph", "factuality", "knowledge-based-learning"]
sources: ["src-paper-2024-kg-retrofitting"]
related: ["concept-knowledge-graph", "concept-factuality", "concept-knowledge-based-learning"]
official_url: "https://doi.org/10.1609/aaai.v38i16.29770"
updated_at: "2026-06-14"
one_line: "LLM 생성 내용을 KG 기반으로 점검하고 수정해 hallucination을 줄이는 retrofitting 접근이다."
---

# Mitigating Large Language Model Hallucinations via Autonomous Knowledge Graph-Based Retrofitting

> **저장 형식:** "Mitigating Large Language Model Hallucinations via Autonomous Knowledge Graph-Based Retrofitting", 2024 AAAI, not-specified

## 한 줄 정의

LLM 생성 내용을 KG 기반으로 점검하고 수정해 hallucination을 줄이는 retrofitting 접근이다.

## 발표 및 출판 정보

- 학회: **AAAI 2024**
- Track: **Main Proceedings**
- Presentation: **not-specified**
- 발표 유형 근거: 공식 세부 유형이 공개적으로 확인되지 않아 `not-specified`로 보존

## 연구 동기: 왜 이 연구가 필요한가?

이 연구의 출발점은 **LLM의 파라미터 기억만으로는 엔터티 사이의 명시적 관계와 출처를 안정적으로 추적하기 어렵다**는 점이다. 동시에 정답처럼 보이는 문장도 실제 근거와 일치하지 않거나 출처를 추적할 수 없을 수 있다. 따라서 이 논문은 다음과 같은 연구 목표를 설정한다: **LLM 생성 내용을 KG 기반으로 점검하고 수정해 hallucination을 줄이는 retrofitting 접근이다.**

## 해결하려는 문제: 무엇이 어려운가?

핵심 문제는 **질문의 엔터티를 올바른 그래프 노드에 연결하고 필요한 관계 경로만 선택해야 한다**는 것이다. 이 과정에서는 추가로 생성된 claim이 검색 근거와 일치하는지 확인하고 잘못된 경로를 차단해야 한다. 즉, 단순히 답을 생성하는 것이 아니라 입력 지식에서 필요한 정보를 선택하고 그 선택이 최종 결과까지 어떻게 이어지는지를 다룬다.

## 제안 방법: 어떻게 해결하는가?

외부 지식을 답변 전 검색뿐 아니라 생성 결과의 사후 교정에도 사용한다. 구체적으로는 구조화된 엔터티, 관계, 하위 그래프를 모델의 입력 또는 탐색 공간으로 사용한다. 여기에 근거 검색, claim 검증, 경로 제약, self-correction 또는 출처 추적을 사용한다는 설계를 결합해, 자유 생성만 사용하는 경우보다 검색 또는 추론 범위를 명시적으로 제한한다.

## 방법의 동작 과정

- **입력과 지식 준비:** 질문의 엔터티를 KG에 연결하고 관련 관계와 하위 그래프를 구성한다.
- **핵심 처리:** 후보 답과 근거의 일치 여부를 검증하고 확인되지 않은 내용을 제거한다.
- **추론 및 선택:** 선택된 지식을 모델이 처리할 표현으로 변환하고 학습 또는 추론 단계에 주입한다.
- **출력과 검증:** 선택된 근거 또는 실행 결과를 바탕으로 답을 만들고 실패 가능성을 점검한다.

## 핵심 기여

- 외부 지식을 답변 전 검색뿐 아니라 생성 결과의 사후 교정에도 사용한다.
- **지식 측면:** 구조화된 엔터티, 관계, 하위 그래프를 모델의 입력 또는 탐색 공간으로 사용한다.
- **추론 측면:** 근거 검색, claim 검증, 경로 제약, self-correction 또는 출처 추적을 사용한다.

## 지식과 추론의 역할

이 논문은 **knowledge-graph, factuality, knowledge-based-learning** 관점에서 분류된다. 지식은 사실 저장소,
검색 공간, 학습 신호 또는 추론 제약으로 사용되고, LLM은 계획·선택·설명·생성을
담당한다.

## 한계 및 읽을 때 주의할 점

KG가 불완전하거나 오래되었을 때 올바른 생성을 잘못 교정할 수 있다.

이 페이지의 설명은 공식 출판 링크와 catalog의 큐레이션 요약을 바탕으로 작성한다.
원문에 기록되지 않은 실험 수치나 세부 결과는 추정해서 추가하지 않는다.

## 관련 Wiki

- [[concept-knowledge-graph]]
- [[concept-factuality]]
- [[concept-knowledge-based-learning]]

## 출처

- [https://doi.org/10.1609/aaai.v38i16.29770](https://doi.org/10.1609/aaai.v38i16.29770)
- Source ID: `src-paper-2024-kg-retrofitting`
