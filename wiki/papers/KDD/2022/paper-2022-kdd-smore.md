---
id: "paper-2022-kdd-smore"
title: "SMORE: Knowledge Graph Completion and Multi-hop Reasoning in Massive Knowledge Graphs"
type: "paper"
status: "reviewed"
year: 2022
venue: "KDD"
tier: "adjacent"
track: "Main Proceedings"
presentation_type: "not-specified"
tags: ["knowledge-graph-completion", "kgqa", "llm-reasoning"]
sources: ["src-paper-2022-kdd-smore"]
related: ["concept-knowledge-graph-completion", "concept-kgqa", "concept-llm-reasoning"]
official_url: "https://doi.org/10.1145/3534678.3539405"
updated_at: "2026-06-14"
one_line: "대규모 KG에서 completion과 multi-hop logical query reasoning을 확장 가능하게 학습하는 시스템이다."
---

# SMORE: Knowledge Graph Completion and Multi-hop Reasoning in Massive Knowledge Graphs

> **저장 형식:** "SMORE: Knowledge Graph Completion and Multi-hop Reasoning in Massive Knowledge Graphs", 2022 KDD, not-specified

## 한 줄 정의

대규모 KG에서 completion과 multi-hop logical query reasoning을 확장 가능하게 학습하는 시스템이다.

## 발표 및 출판 정보

- 학회: **KDD 2022**
- Track: **Main Proceedings**
- Presentation: **not-specified**
- 발표 유형 근거: 공식 세부 유형이 공개적으로 확인되지 않아 `not-specified`로 보존

## 연구 동기: 왜 이 연구가 필요한가?

이 연구의 출발점은 **실제 KG는 누락된 관계와 새 엔터티 때문에 항상 불완전하다**는 점이다. 동시에 자연어 질문과 KG의 엔터티·관계 표현 사이에는 형식과 의미의 차이가 있다. 따라서 이 논문은 다음과 같은 연구 목표를 설정한다: **대규모 KG에서 completion과 multi-hop logical query reasoning을 확장 가능하게 학습하는 시스템이다.**

## 해결하려는 문제: 무엇이 어려운가?

핵심 문제는 **관측되지 않은 triple 중 사실일 가능성이 높은 후보를 정확하게 순위화해야 한다**는 것이다. 이 과정에서는 추가로 질문을 실행 가능한 관계 경로나 query로 바꾸고 multi-hop 답을 찾아야 한다. 즉, 단순히 답을 생성하는 것이 아니라 입력 지식에서 필요한 정보를 선택하고 그 선택이 최종 결과까지 어떻게 이어지는지를 다룬다.

## 제안 방법: 어떻게 해결하는가?

이후 LLM-KG 방법과 비교할 수 있는 대규모 symbolic query reasoning 기반선을 제공한다. 구체적으로는 그래프 구조와 엔터티 텍스트를 이용해 누락된 head, relation 또는 tail을 예측한다. 여기에 엔터티 연결, 관계 선택, 경로 탐색, query 실행을 결합해 답을 찾는다는 설계를 결합해, 자유 생성만 사용하는 경우보다 검색 또는 추론 범위를 명시적으로 제한한다.

## 방법의 동작 과정

- **입력과 지식 준비:** 불완전한 triple의 후보를 생성하고 구조 및 의미 점수로 순위화한다.
- **핵심 처리:** 질문 의도와 답 타입을 분석해 엔터티 및 관계 후보를 선택한다.
- **추론 및 선택:** 중간 추론 후보를 생성하고 문제의 제약과 확보한 근거를 기준으로 비교한다.
- **출력과 검증:** 선택된 근거 또는 실행 결과를 바탕으로 답을 만들고 실패 가능성을 점검한다.

## 핵심 기여

- 이후 LLM-KG 방법과 비교할 수 있는 대규모 symbolic query reasoning 기반선을 제공한다.
- **지식 측면:** 그래프 구조와 엔터티 텍스트를 이용해 누락된 head, relation 또는 tail을 예측한다.
- **추론 측면:** 엔터티 연결, 관계 선택, 경로 탐색, query 실행을 결합해 답을 찾는다.

## 지식과 추론의 역할

이 논문은 **knowledge-graph-completion, kgqa, llm-reasoning** 관점에서 분류된다. 지식은 사실 저장소,
검색 공간, 학습 신호 또는 추론 제약으로 사용되고, LLM은 계획·선택·설명·생성을
담당한다.

## 한계 및 읽을 때 주의할 점

자연어 질문 이해와 생성형 설명을 직접 다루지 않는다.

이 페이지의 설명은 공식 출판 링크와 catalog의 큐레이션 요약을 바탕으로 작성한다.
원문에 기록되지 않은 실험 수치나 세부 결과는 추정해서 추가하지 않는다.

## 관련 Wiki

- [[concept-knowledge-graph-completion]]
- [[concept-kgqa]]
- [[concept-llm-reasoning]]

## 출처

- [https://doi.org/10.1145/3534678.3539405](https://doi.org/10.1145/3534678.3539405)
- Source ID: `src-paper-2022-kdd-smore`
