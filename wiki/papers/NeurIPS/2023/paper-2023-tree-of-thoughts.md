---
id: "paper-2023-tree-of-thoughts"
title: "Tree of Thoughts: Deliberate Problem Solving with Large Language Models"
type: "paper"
status: "reviewed"
year: 2023
venue: "NeurIPS"
tier: "background"
track: "Main Proceedings"
presentation_type: "not-specified"
tags: ["llm-reasoning", "agentic-planning"]
sources: ["src-paper-2023-tree-of-thoughts"]
related: ["concept-llm-reasoning", "concept-agentic-planning"]
official_url: "https://arxiv.org/abs/2305.10601"
updated_at: "2026-06-14"
one_line: "여러 중간 사고 상태를 트리로 탐색하고 평가·백트래킹하는 deliberate reasoning 프레임워크다."
---

# Tree of Thoughts: Deliberate Problem Solving with Large Language Models

> **저장 형식:** "Tree of Thoughts: Deliberate Problem Solving with Large Language Models", 2023 NeurIPS, not-specified

## 한 줄 정의

여러 중간 사고 상태를 트리로 탐색하고 평가·백트래킹하는 deliberate reasoning 프레임워크다.

## 발표 및 출판 정보

- 학회: **NeurIPS 2023**
- Track: **Main Proceedings**
- Presentation: **not-specified**
- 발표 유형 근거: 공식 세부 유형이 공개적으로 확인되지 않아 `not-specified`로 보존

## 연구 동기: 왜 이 연구가 필요한가?

이 연구의 출발점은 **한 번의 응답 생성만으로는 다단계 조건과 중간 판단이 필요한 문제에서 오류가 누적되기 쉽다**는 점이다. 동시에 검색 결과를 한 번 읽는 방식은 실패를 관찰하고 경로를 수정해야 하는 장기 문제에 부족하다. 따라서 이 논문은 다음과 같은 연구 목표를 설정한다: **여러 중간 사고 상태를 트리로 탐색하고 평가·백트래킹하는 deliberate reasoning 프레임워크다.**

## 해결하려는 문제: 무엇이 어려운가?

핵심 문제는 **복합 문제를 하위 단계로 나누고 타당한 중간 추론 경로를 선택해야 한다**는 것이다. 이 과정에서는 추가로 현재 상태에 맞는 다음 검색·탐색 행동을 선택하고 불필요한 반복을 피해야 한다. 즉, 단순히 답을 생성하는 것이 아니라 입력 지식에서 필요한 정보를 선택하고 그 선택이 최종 결과까지 어떻게 이어지는지를 다룬다.

## 제안 방법: 어떻게 해결하는가?

이후 KG relation path 탐색과 self-correcting graph agent를 이해하는 배경이 된다. 구체적으로는 중간 추론 상태, 계획, 후보 경로 또는 검증 단계를 명시적으로 사용한다. 여기에 계획, 행동, 관찰, 평가, 수정의 반복 loop로 지식 공간을 탐색한다는 설계를 결합해, 자유 생성만 사용하는 경우보다 검색 또는 추론 범위를 명시적으로 제한한다.

## 방법의 동작 과정

- **입력과 지식 준비:** 중간 추론 후보를 생성하고 문제의 제약과 확보한 근거를 기준으로 비교한다.
- **핵심 처리:** 현재 근거의 충분성을 평가하고 다음 검색 또는 탐색 행동을 계획한다.
- **추론 및 선택:** 현재 근거의 충분성을 평가하고 다음 검색 또는 탐색 행동을 계획한다.
- **출력과 검증:** 선택된 근거 또는 실행 결과를 바탕으로 답을 만들고 실패 가능성을 점검한다.

## 핵심 기여

- 이후 KG relation path 탐색과 self-correcting graph agent를 이해하는 배경이 된다.
- **지식 측면:** 중간 추론 상태, 계획, 후보 경로 또는 검증 단계를 명시적으로 사용한다.
- **추론 측면:** 계획, 행동, 관찰, 평가, 수정의 반복 loop로 지식 공간을 탐색한다.

## 지식과 추론의 역할

이 논문은 **llm-reasoning, agentic-planning** 관점에서 분류된다. 지식은 사실 저장소,
검색 공간, 학습 신호 또는 추론 제약으로 사용되고, LLM은 계획·선택·설명·생성을
담당한다.

## 한계 및 읽을 때 주의할 점

탐색 분기와 평가 호출이 많아지면 계산 비용이 빠르게 증가한다.

이 페이지의 설명은 공식 출판 링크와 catalog의 큐레이션 요약을 바탕으로 작성한다.
원문에 기록되지 않은 실험 수치나 세부 결과는 추정해서 추가하지 않는다.

## 관련 Wiki

- [[concept-llm-reasoning]]
- [[concept-agentic-planning]]

## 출처

- [https://arxiv.org/abs/2305.10601](https://arxiv.org/abs/2305.10601)
- Source ID: `src-paper-2023-tree-of-thoughts`
