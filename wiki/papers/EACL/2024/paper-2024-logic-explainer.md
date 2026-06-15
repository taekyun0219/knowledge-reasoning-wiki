---
id: "paper-2024-logic-explainer"
title: "Enhancing Ethical Explanations of Large Language Models through Iterative Symbolic Refinement"
type: "paper"
status: "reviewed"
year: 2024
venue: "EACL"
tier: "adjacent"
track: "Main Long Paper"
presentation_type: "not-specified"
tags: ["neuro-symbolic-reasoning", "llm-reasoning", "factuality"]
sources: ["src-paper-2024-logic-explainer"]
related: ["concept-neuro-symbolic-reasoning", "concept-llm-reasoning", "concept-factuality"]
official_url: "https://aclanthology.org/2024.eacl-long.1/"
updated_at: "2026-06-14"
one_line: "LLM 설명을 backward-chaining symbolic solver로 반복 검증하고 보완하는 Logic-Explainer를 제안한다."
---

# Enhancing Ethical Explanations of Large Language Models through Iterative Symbolic Refinement

> **저장 형식:** "Enhancing Ethical Explanations of Large Language Models through Iterative Symbolic Refinement", 2024 EACL, not-specified

## 한 줄 정의

LLM 설명을 backward-chaining symbolic solver로 반복 검증하고 보완하는 Logic-Explainer를 제안한다.

## 발표 및 출판 정보

- 학회: **EACL 2024**
- Track: **Main Long Paper**
- Presentation: **not-specified**
- 발표 유형 근거: 공식 세부 유형이 공개적으로 확인되지 않아 `not-specified`로 보존

## 연구 동기: 왜 이 연구가 필요한가?

이 연구의 출발점은 **LLM의 유연한 생성 능력만으로는 규칙 준수와 proof의 정확성을 보장하기 어렵다**는 점이다. 동시에 한 번의 응답 생성만으로는 다단계 조건과 중간 판단이 필요한 문제에서 오류가 누적되기 쉽다. 따라서 이 논문은 다음과 같은 연구 목표를 설정한다: **LLM 설명을 backward-chaining symbolic solver로 반복 검증하고 보완하는 Logic-Explainer를 제안한다.**

## 해결하려는 문제: 무엇이 어려운가?

핵심 문제는 **자연어 표현을 실행 가능한 symbol과 규칙으로 연결하고 결과를 검증해야 한다**는 것이다. 이 과정에서는 추가로 복합 문제를 하위 단계로 나누고 타당한 중간 추론 경로를 선택해야 한다. 즉, 단순히 답을 생성하는 것이 아니라 입력 지식에서 필요한 정보를 선택하고 그 선택이 최종 결과까지 어떻게 이어지는지를 다룬다.

## 제안 방법: 어떻게 해결하는가?

자연어 추론과 형식적 proof를 함께 제공하는 neuro-symbolic 유지보수 패턴을 보여준다. 구체적으로는 신경 모델의 표현과 symbolic rule, solver 또는 실행기를 결합한다. 여기에 중간 추론 상태, 계획, 후보 경로 또는 검증 단계를 명시적으로 사용한다는 설계를 결합해, 자유 생성만 사용하는 경우보다 검색 또는 추론 범위를 명시적으로 제한한다.

## 방법의 동작 과정

- **입력과 지식 준비:** 언어 입력을 규칙이나 프로그램 형태로 변환하고 symbolic 실행 결과를 확인한다.
- **핵심 처리:** 중간 추론 후보를 생성하고 문제의 제약과 확보한 근거를 기준으로 비교한다.
- **추론 및 선택:** 후보 답과 근거의 일치 여부를 검증하고 확인되지 않은 내용을 제거한다.
- **출력과 검증:** 선택된 근거 또는 실행 결과를 바탕으로 답을 만들고 실패 가능성을 점검한다.

## 핵심 기여

- 자연어 추론과 형식적 proof를 함께 제공하는 neuro-symbolic 유지보수 패턴을 보여준다.
- **지식 측면:** 신경 모델의 표현과 symbolic rule, solver 또는 실행기를 결합한다.
- **추론 측면:** 중간 추론 상태, 계획, 후보 경로 또는 검증 단계를 명시적으로 사용한다.

## 지식과 추론의 역할

이 논문은 **neuro-symbolic-reasoning, llm-reasoning, factuality** 관점에서 분류된다. 지식은 사실 저장소,
검색 공간, 학습 신호 또는 추론 제약으로 사용되고, LLM은 계획·선택·설명·생성을
담당한다.

## 한계 및 읽을 때 주의할 점

명시적 규칙으로 표현하기 어려운 지식에는 symbolic refinement가 제한된다.

이 페이지의 설명은 공식 출판 링크와 catalog의 큐레이션 요약을 바탕으로 작성한다.
원문에 기록되지 않은 실험 수치나 세부 결과는 추정해서 추가하지 않는다.

## 관련 Wiki

- [[concept-neuro-symbolic-reasoning]]
- [[concept-llm-reasoning]]
- [[concept-factuality]]

## 출처

- [https://aclanthology.org/2024.eacl-long.1/](https://aclanthology.org/2024.eacl-long.1/)
- Source ID: `src-paper-2024-logic-explainer`
