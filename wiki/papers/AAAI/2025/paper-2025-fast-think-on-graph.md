---
id: "paper-2025-fast-think-on-graph"
title: "Fast Think-on-Graph: Wider, Deeper and Faster Reasoning of Large Language Model on Knowledge Graph"
type: "paper"
status: "reviewed"
year: 2025
venue: "AAAI"
tier: "core"
track: "Main Proceedings"
presentation_type: "not-specified"
tags: ["knowledge-graph", "agentic-planning", "kgqa"]
sources: ["src-paper-2025-fast-think-on-graph"]
related: ["concept-knowledge-graph", "concept-agentic-planning", "concept-kgqa"]
official_url: "https://doi.org/10.1609/aaai.v39i23.34635"
updated_at: "2026-06-14"
one_line: "Think-on-Graph 계열의 탐색 폭, 깊이, 실행 효율을 개선하는 KG reasoning 프레임워크다."
---

# Fast Think-on-Graph: Wider, Deeper and Faster Reasoning of Large Language Model on Knowledge Graph

> **저장 형식:** "Fast Think-on-Graph: Wider, Deeper and Faster Reasoning of Large Language Model on Knowledge Graph", 2025 AAAI, not-specified

## 한 줄 정의

Think-on-Graph 계열의 탐색 폭, 깊이, 실행 효율을 개선하는 KG reasoning 프레임워크다.

## 발표 및 출판 정보

- 학회: **AAAI 2025**
- Track: **Main Proceedings**
- Presentation: **not-specified**
- 발표 유형 근거: 공식 세부 유형이 공개적으로 확인되지 않아 `not-specified`로 보존

## 연구 동기: 왜 이 연구가 필요한가?

이 연구의 출발점은 **LLM의 파라미터 기억만으로는 엔터티 사이의 명시적 관계와 출처를 안정적으로 추적하기 어렵다**는 점이다. 동시에 검색 결과를 한 번 읽는 방식은 실패를 관찰하고 경로를 수정해야 하는 장기 문제에 부족하다. 따라서 이 논문은 다음과 같은 연구 목표를 설정한다: **Think-on-Graph 계열의 탐색 폭, 깊이, 실행 효율을 개선하는 KG reasoning 프레임워크다.**

## 해결하려는 문제: 무엇이 어려운가?

핵심 문제는 **질문의 엔터티를 올바른 그래프 노드에 연결하고 필요한 관계 경로만 선택해야 한다**는 것이다. 이 과정에서는 추가로 현재 상태에 맞는 다음 검색·탐색 행동을 선택하고 불필요한 반복을 피해야 한다. 즉, 단순히 답을 생성하는 것이 아니라 입력 지식에서 필요한 정보를 선택하고 그 선택이 최종 결과까지 어떻게 이어지는지를 다룬다.

## 제안 방법: 어떻게 해결하는가?

graph agent의 성능뿐 아니라 실제 탐색 비용을 주요 문제로 다룬다. 구체적으로는 구조화된 엔터티, 관계, 하위 그래프를 모델의 입력 또는 탐색 공간으로 사용한다. 여기에 계획, 행동, 관찰, 평가, 수정의 반복 loop로 지식 공간을 탐색한다는 설계를 결합해, 자유 생성만 사용하는 경우보다 검색 또는 추론 범위를 명시적으로 제한한다.

## 방법의 동작 과정

- **입력과 지식 준비:** 질문의 엔터티를 KG에 연결하고 관련 관계와 하위 그래프를 구성한다.
- **핵심 처리:** 현재 근거의 충분성을 평가하고 다음 검색 또는 탐색 행동을 계획한다.
- **추론 및 선택:** 질문 의도와 답 타입을 분석해 엔터티 및 관계 후보를 선택한다.
- **출력과 검증:** 선택된 근거 또는 실행 결과를 바탕으로 답을 만들고 실패 가능성을 점검한다.

## 핵심 기여

- graph agent의 성능뿐 아니라 실제 탐색 비용을 주요 문제로 다룬다.
- **지식 측면:** 구조화된 엔터티, 관계, 하위 그래프를 모델의 입력 또는 탐색 공간으로 사용한다.
- **추론 측면:** 계획, 행동, 관찰, 평가, 수정의 반복 loop로 지식 공간을 탐색한다.

## 지식과 추론의 역할

이 논문은 **knowledge-graph, agentic-planning, kgqa** 관점에서 분류된다. 지식은 사실 저장소,
검색 공간, 학습 신호 또는 추론 제약으로 사용되고, LLM은 계획·선택·설명·생성을
담당한다.

## 한계 및 읽을 때 주의할 점

효율화된 탐색에서도 초기 relation ranking 오류는 남는다.

이 페이지의 설명은 공식 출판 링크와 catalog의 큐레이션 요약을 바탕으로 작성한다.
원문에 기록되지 않은 실험 수치나 세부 결과는 추정해서 추가하지 않는다.

## 관련 Wiki

- [[concept-knowledge-graph]]
- [[concept-agentic-planning]]
- [[concept-kgqa]]

## 출처

- [https://doi.org/10.1609/aaai.v39i23.34635](https://doi.org/10.1609/aaai.v39i23.34635)
- Source ID: `src-paper-2025-fast-think-on-graph`
