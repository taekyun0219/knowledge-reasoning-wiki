---
id: "paper-2023-self-consistency"
title: "Self-Consistency Improves Chain of Thought Reasoning in Language Models"
type: "paper"
status: "reviewed"
year: 2023
venue: "ICLR"
tier: "background"
track: "Main Conference"
presentation_type: "poster"
tags: ["llm-reasoning", "factuality"]
sources: ["src-paper-2023-self-consistency"]
related: ["concept-llm-reasoning", "concept-factuality"]
official_url: "https://arxiv.org/abs/2203.11171"
updated_at: "2026-06-14"
one_line: "서로 다른 추론 경로를 여러 번 생성한 뒤 가장 일관된 답을 선택하는 decoding 전략을 제안한다."
presentation_source_url: "https://openreview.net/forum?id=1PL1NIMMrw"
---

# Self-Consistency Improves Chain of Thought Reasoning in Language Models

> **저장 형식:** "Self-Consistency Improves Chain of Thought Reasoning in Language Models", 2023 ICLR, poster

## 한 줄 정의

서로 다른 추론 경로를 여러 번 생성한 뒤 가장 일관된 답을 선택하는 decoding 전략을 제안한다.

## 발표 및 출판 정보

- 학회: **ICLR 2023**
- Track: **Main Conference**
- Presentation: **poster**
- 발표 유형 근거: [https://openreview.net/forum?id=1PL1NIMMrw](https://openreview.net/forum?id=1PL1NIMMrw)

## 연구 동기: 왜 이 연구가 필요한가?

이 연구의 출발점은 **한 번의 응답 생성만으로는 다단계 조건과 중간 판단이 필요한 문제에서 오류가 누적되기 쉽다**는 점이다. 동시에 정답처럼 보이는 문장도 실제 근거와 일치하지 않거나 출처를 추적할 수 없을 수 있다. 따라서 이 논문은 다음과 같은 연구 목표를 설정한다: **서로 다른 추론 경로를 여러 번 생성한 뒤 가장 일관된 답을 선택하는 decoding 전략을 제안한다.**

## 해결하려는 문제: 무엇이 어려운가?

핵심 문제는 **복합 문제를 하위 단계로 나누고 타당한 중간 추론 경로를 선택해야 한다**는 것이다. 이 과정에서는 추가로 생성된 claim이 검색 근거와 일치하는지 확인하고 잘못된 경로를 차단해야 한다. 즉, 단순히 답을 생성하는 것이 아니라 입력 지식에서 필요한 정보를 선택하고 그 선택이 최종 결과까지 어떻게 이어지는지를 다룬다.

## 제안 방법: 어떻게 해결하는가?

단일 greedy 추론보다 복수 경로와 합의가 복합 추론의 안정성을 높일 수 있음을 보여준다. 구체적으로는 중간 추론 상태, 계획, 후보 경로 또는 검증 단계를 명시적으로 사용한다. 여기에 근거 검색, claim 검증, 경로 제약, self-correction 또는 출처 추적을 사용한다는 설계를 결합해, 자유 생성만 사용하는 경우보다 검색 또는 추론 범위를 명시적으로 제한한다.

## 방법의 동작 과정

- **입력과 지식 준비:** 중간 추론 후보를 생성하고 문제의 제약과 확보한 근거를 기준으로 비교한다.
- **핵심 처리:** 후보 답과 근거의 일치 여부를 검증하고 확인되지 않은 내용을 제거한다.
- **추론 및 선택:** 후보 답과 근거의 일치 여부를 검증하고 확인되지 않은 내용을 제거한다.
- **출력과 검증:** 선택된 근거 또는 실행 결과를 바탕으로 답을 만들고 실패 가능성을 점검한다.

## 핵심 기여

- 단일 greedy 추론보다 복수 경로와 합의가 복합 추론의 안정성을 높일 수 있음을 보여준다.
- **지식 측면:** 중간 추론 상태, 계획, 후보 경로 또는 검증 단계를 명시적으로 사용한다.
- **추론 측면:** 근거 검색, claim 검증, 경로 제약, self-correction 또는 출처 추적을 사용한다.

## 지식과 추론의 역할

이 논문은 **llm-reasoning, factuality** 관점에서 분류된다. 지식은 사실 저장소,
검색 공간, 학습 신호 또는 추론 제약으로 사용되고, LLM은 계획·선택·설명·생성을
담당한다.

## 한계 및 읽을 때 주의할 점

외부 지식의 정확성을 직접 보장하지 않으며 여러 번의 추론으로 비용이 증가한다.

이 페이지의 설명은 공식 출판 링크와 catalog의 큐레이션 요약을 바탕으로 작성한다.
원문에 기록되지 않은 실험 수치나 세부 결과는 추정해서 추가하지 않는다.

## 관련 Wiki

- [[concept-llm-reasoning]]
- [[concept-factuality]]

## 출처

- [https://arxiv.org/abs/2203.11171](https://arxiv.org/abs/2203.11171)
- Source ID: `src-paper-2023-self-consistency`
