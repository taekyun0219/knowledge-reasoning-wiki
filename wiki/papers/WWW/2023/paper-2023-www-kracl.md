---
id: "paper-2023-www-kracl"
title: "KRACL: Contrastive Learning with Graph Context Modeling for Sparse Knowledge Graph Completion"
type: "paper"
status: "reviewed"
year: 2023
venue: "WWW"
tier: "adjacent"
track: "Main Research"
presentation_type: "not-specified"
tags: ["knowledge-graph-completion", "knowledge-based-learning"]
sources: ["src-paper-2023-www-kracl"]
related: ["concept-knowledge-graph-completion", "concept-knowledge-based-learning"]
official_url: "https://doi.org/10.1145/3543507.3583412"
updated_at: "2026-06-14"
one_line: "희소한 KG에서 graph context와 contrastive learning을 이용해 relation representation을 학습한다."
---

# KRACL: Contrastive Learning with Graph Context Modeling for Sparse Knowledge Graph Completion

> **저장 형식:** "KRACL: Contrastive Learning with Graph Context Modeling for Sparse Knowledge Graph Completion", 2023 WWW, not-specified

## 한 줄 정의

희소한 KG에서 graph context와 contrastive learning을 이용해 relation representation을 학습한다.

## 발표 및 출판 정보

- 학회: **WWW 2023**
- Track: **Main Research**
- Presentation: **not-specified**
- 발표 유형 근거: 공식 세부 유형이 공개적으로 확인되지 않아 `not-specified`로 보존

## 연구 동기: 왜 이 연구가 필요한가?

이 연구의 출발점은 **실제 KG는 누락된 관계와 새 엔터티 때문에 항상 불완전하다**는 점이다. 동시에 모델이 데이터에서 암묵적으로 학습한 지식은 최신성, 수정 가능성, 출처 측면에서 한계가 있다. 따라서 이 논문은 다음과 같은 연구 목표를 설정한다: **희소한 KG에서 graph context와 contrastive learning을 이용해 relation representation을 학습한다.**

## 해결하려는 문제: 무엇이 어려운가?

핵심 문제는 **관측되지 않은 triple 중 사실일 가능성이 높은 후보를 정확하게 순위화해야 한다**는 것이다. 이 과정에서는 추가로 외부 지식과 언어모델 표현을 정렬하면서 기존 언어 능력을 보존해야 한다. 즉, 단순히 답을 생성하는 것이 아니라 입력 지식에서 필요한 정보를 선택하고 그 선택이 최종 결과까지 어떻게 이어지는지를 다룬다.

## 제안 방법: 어떻게 해결하는가?

구조적 문맥이 부족한 KGC에서 negative signal과 주변 그래프 정보를 결합한다. 구체적으로는 그래프 구조와 엔터티 텍스트를 이용해 누락된 head, relation 또는 tail을 예측한다. 여기에 외부 지식을 context, 학습 신호, adapter 또는 구조 제약으로 모델에 주입한다는 설계를 결합해, 자유 생성만 사용하는 경우보다 검색 또는 추론 범위를 명시적으로 제한한다.

## 방법의 동작 과정

- **입력과 지식 준비:** 불완전한 triple의 후보를 생성하고 구조 및 의미 점수로 순위화한다.
- **핵심 처리:** 선택된 지식을 모델이 처리할 표현으로 변환하고 학습 또는 추론 단계에 주입한다.
- **추론 및 선택:** 선택된 지식을 모델이 처리할 표현으로 변환하고 학습 또는 추론 단계에 주입한다.
- **출력과 검증:** 선택된 근거 또는 실행 결과를 바탕으로 답을 만들고 실패 가능성을 점검한다.

## 핵심 기여

- 구조적 문맥이 부족한 KGC에서 negative signal과 주변 그래프 정보를 결합한다.
- **지식 측면:** 그래프 구조와 엔터티 텍스트를 이용해 누락된 head, relation 또는 tail을 예측한다.
- **추론 측면:** 외부 지식을 context, 학습 신호, adapter 또는 구조 제약으로 모델에 주입한다.

## 지식과 추론의 역할

이 논문은 **knowledge-graph-completion, knowledge-based-learning** 관점에서 분류된다. 지식은 사실 저장소,
검색 공간, 학습 신호 또는 추론 제약으로 사용되고, LLM은 계획·선택·설명·생성을
담당한다.

## 한계 및 읽을 때 주의할 점

텍스트 설명과 생성형 LLM 지식을 사용하지 않아 long-tail semantic knowledge가 제한될 수 있다.

이 페이지의 설명은 공식 출판 링크와 catalog의 큐레이션 요약을 바탕으로 작성한다.
원문에 기록되지 않은 실험 수치나 세부 결과는 추정해서 추가하지 않는다.

## 관련 Wiki

- [[concept-knowledge-graph-completion]]
- [[concept-knowledge-based-learning]]

## 출처

- [https://doi.org/10.1145/3543507.3583412](https://doi.org/10.1145/3543507.3583412)
- Source ID: `src-paper-2023-www-kracl`
