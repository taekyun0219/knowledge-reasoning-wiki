---
id: "paper-2025-www-lp-dixit"
title: "LP-DIXIT: Evaluating Explanations for Link Predictions on Knowledge Graphs using Large Language Models"
type: "paper"
status: "reviewed"
year: 2025
venue: "WWW"
tier: "adjacent"
track: "Main Research"
presentation_type: "not-specified"
tags: ["knowledge-graph-completion", "factuality", "llm-reasoning"]
sources: ["src-paper-2025-www-lp-dixit"]
related: ["concept-knowledge-graph-completion", "concept-factuality", "concept-llm-reasoning"]
official_url: "https://doi.org/10.1145/3696410.3714667"
updated_at: "2026-06-14"
one_line: "LLM을 이용해 KG link prediction 설명의 품질을 평가하는 프레임워크다."
---

# LP-DIXIT: Evaluating Explanations for Link Predictions on Knowledge Graphs using Large Language Models

> **저장 형식:** "LP-DIXIT: Evaluating Explanations for Link Predictions on Knowledge Graphs using Large Language Models", 2025 WWW, not-specified

## 한 줄 정의

LLM을 이용해 KG link prediction 설명의 품질을 평가하는 프레임워크다.

## 발표 및 출판 정보

- 학회: **WWW 2025**
- Track: **Main Research**
- Presentation: **not-specified**
- 발표 유형 근거: 공식 세부 유형이 공개적으로 확인되지 않아 `not-specified`로 보존

## 연구 동기: 왜 이 연구가 필요한가?

이 연구의 출발점은 **실제 KG는 누락된 관계와 새 엔터티 때문에 항상 불완전하다**는 점이다. 동시에 정답처럼 보이는 문장도 실제 근거와 일치하지 않거나 출처를 추적할 수 없을 수 있다. 따라서 이 논문은 다음과 같은 연구 목표를 설정한다: **LLM을 이용해 KG link prediction 설명의 품질을 평가하는 프레임워크다.**

## 해결하려는 문제: 무엇이 어려운가?

핵심 문제는 **관측되지 않은 triple 중 사실일 가능성이 높은 후보를 정확하게 순위화해야 한다**는 것이다. 이 과정에서는 추가로 생성된 claim이 검색 근거와 일치하는지 확인하고 잘못된 경로를 차단해야 한다. 즉, 단순히 답을 생성하는 것이 아니라 입력 지식에서 필요한 정보를 선택하고 그 선택이 최종 결과까지 어떻게 이어지는지를 다룬다.

## 제안 방법: 어떻게 해결하는가?

이 논문의 방법은 새 모델의 정확도만 높이는 것보다 기존 방법의 신뢰성 또는 설명 품질을 체계적으로 측정하는 데 초점을 둔다. 예측 정확도와 별개로 자연어 explanation의 유용성과 정합성을 평가 대상으로 둔다. 비교 조건과 평가 기준을 통해 어떤 상황에서 지식 기반 접근이 실제로 도움이 되는지 확인한다.

## 방법의 동작 과정

- **평가 대상 구성:** 불완전한 triple의 후보를 생성하고 구조 및 의미 점수로 순위화한다.
- **비교 조건 설정:** 지식 사용 여부나 추론 방식이 다른 기준선을 동일한 조건에서 비교한다.
- **결과 측정:** 정답 정확도뿐 아니라 근거, 설명, 일관성 또는 실패 유형을 함께 확인한다.
- **오류 분석:** 성능 향상이 나타나는 조건과 여전히 남는 오류를 분리해 해석한다.

## 핵심 기여

- 예측 정확도와 별개로 자연어 explanation의 유용성과 정합성을 평가 대상으로 둔다.
- **지식 측면:** 그래프 구조와 엔터티 텍스트를 이용해 누락된 head, relation 또는 tail을 예측한다.
- **추론 측면:** 근거 검색, claim 검증, 경로 제약, self-correction 또는 출처 추적을 사용한다.

## 지식과 추론의 역할

이 논문은 **knowledge-graph-completion, factuality, llm-reasoning** 관점에서 분류된다. 지식은 사실 저장소,
검색 공간, 학습 신호 또는 추론 제약으로 사용되고, LLM은 계획·선택·설명·생성을
담당한다.

## 한계 및 읽을 때 주의할 점

LLM evaluator의 편향과 일관성 문제가 평가 결과에 영향을 줄 수 있다.

이 페이지의 설명은 공식 출판 링크와 catalog의 큐레이션 요약을 바탕으로 작성한다.
원문에 기록되지 않은 실험 수치나 세부 결과는 추정해서 추가하지 않는다.

## 관련 Wiki

- [[concept-knowledge-graph-completion]]
- [[concept-factuality]]
- [[concept-llm-reasoning]]

## 출처

- [https://doi.org/10.1145/3696410.3714667](https://doi.org/10.1145/3696410.3714667)
- Source ID: `src-paper-2025-www-lp-dixit`
