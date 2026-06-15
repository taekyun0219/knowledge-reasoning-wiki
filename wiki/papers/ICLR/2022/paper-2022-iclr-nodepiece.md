---
id: "paper-2022-iclr-nodepiece"
title: "NodePiece: Compositional and Parameter-Efficient Representations of Large Knowledge Graphs"
type: "paper"
status: "reviewed"
year: 2022
venue: "ICLR"
tier: "adjacent"
track: "Main Conference"
presentation_type: "poster"
tags: ["knowledge-graph", "knowledge-graph-completion", "knowledge-based-learning"]
sources: ["src-paper-2022-iclr-nodepiece"]
related: ["concept-knowledge-graph", "concept-knowledge-graph-completion", "concept-knowledge-based-learning"]
official_url: "https://openreview.net/forum?id=xMJWUKJnFSw"
updated_at: "2026-06-14"
one_line: "대규모 KG의 각 노드를 개별 파라미터로 저장하는 대신 anchor와 relation token의 조합으로 표현한다."
presentation_source_url: "https://openreview.net/forum?id=xMJWUKJnFSw"
---

# NodePiece: Compositional and Parameter-Efficient Representations of Large Knowledge Graphs

> **저장 형식:** "NodePiece: Compositional and Parameter-Efficient Representations of Large Knowledge Graphs", 2022 ICLR, poster

## 한 줄 정의

대규모 KG의 각 노드를 개별 파라미터로 저장하는 대신 anchor와 relation token의 조합으로 표현한다.

## 발표 및 출판 정보

- 학회: **ICLR 2022**
- Track: **Main Conference**
- Presentation: **poster**
- 발표 유형 근거: [https://openreview.net/forum?id=xMJWUKJnFSw](https://openreview.net/forum?id=xMJWUKJnFSw)

## 연구 동기: 왜 이 연구가 필요한가?

이 연구의 출발점은 **LLM의 파라미터 기억만으로는 엔터티 사이의 명시적 관계와 출처를 안정적으로 추적하기 어렵다**는 점이다. 동시에 실제 KG는 누락된 관계와 새 엔터티 때문에 항상 불완전하다. 따라서 이 논문은 다음과 같은 연구 목표를 설정한다: **대규모 KG의 각 노드를 개별 파라미터로 저장하는 대신 anchor와 relation token의 조합으로 표현한다.**

## 해결하려는 문제: 무엇이 어려운가?

핵심 문제는 **질문의 엔터티를 올바른 그래프 노드에 연결하고 필요한 관계 경로만 선택해야 한다**는 것이다. 이 과정에서는 추가로 관측되지 않은 triple 중 사실일 가능성이 높은 후보를 정확하게 순위화해야 한다. 즉, 단순히 답을 생성하는 것이 아니라 입력 지식에서 필요한 정보를 선택하고 그 선택이 최종 결과까지 어떻게 이어지는지를 다룬다.

## 제안 방법: 어떻게 해결하는가?

파라미터 효율적인 compositional representation으로 큰 KG와 inductive setting을 다룬다. 구체적으로는 구조화된 엔터티, 관계, 하위 그래프를 모델의 입력 또는 탐색 공간으로 사용한다. 여기에 그래프 구조와 엔터티 텍스트를 이용해 누락된 head, relation 또는 tail을 예측한다는 설계를 결합해, 자유 생성만 사용하는 경우보다 검색 또는 추론 범위를 명시적으로 제한한다.

## 방법의 동작 과정

- **입력과 지식 준비:** 질문의 엔터티를 KG에 연결하고 관련 관계와 하위 그래프를 구성한다.
- **핵심 처리:** 불완전한 triple의 후보를 생성하고 구조 및 의미 점수로 순위화한다.
- **추론 및 선택:** 선택된 지식을 모델이 처리할 표현으로 변환하고 학습 또는 추론 단계에 주입한다.
- **출력과 검증:** 선택된 근거 또는 실행 결과를 바탕으로 답을 만들고 실패 가능성을 점검한다.

## 핵심 기여

- 파라미터 효율적인 compositional representation으로 큰 KG와 inductive setting을 다룬다.
- **지식 측면:** 구조화된 엔터티, 관계, 하위 그래프를 모델의 입력 또는 탐색 공간으로 사용한다.
- **추론 측면:** 그래프 구조와 엔터티 텍스트를 이용해 누락된 head, relation 또는 tail을 예측한다.

## 지식과 추론의 역할

이 논문은 **knowledge-graph, knowledge-graph-completion, knowledge-based-learning** 관점에서 분류된다. 지식은 사실 저장소,
검색 공간, 학습 신호 또는 추론 제약으로 사용되고, LLM은 계획·선택·설명·생성을
담당한다.

## 한계 및 읽을 때 주의할 점

anchor 선택과 tokenization이 구조적 정보 보존에 직접 영향을 준다.

이 페이지의 설명은 공식 출판 링크와 catalog의 큐레이션 요약을 바탕으로 작성한다.
원문에 기록되지 않은 실험 수치나 세부 결과는 추정해서 추가하지 않는다.

## 관련 Wiki

- [[concept-knowledge-graph]]
- [[concept-knowledge-graph-completion]]
- [[concept-knowledge-based-learning]]

## 출처

- [https://openreview.net/forum?id=xMJWUKJnFSw](https://openreview.net/forum?id=xMJWUKJnFSw)
- Source ID: `src-paper-2022-iclr-nodepiece`
