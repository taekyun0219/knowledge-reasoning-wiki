---
id: "paper-2025-biomedicine-survey"
title: "A Survey on Unifying Large Language Models and Knowledge Graphs for Biomedicine and Healthcare"
type: "paper"
status: "reviewed"
year: 2025
venue: "KDD"
tier: "background"
track: "Main Proceedings"
presentation_type: "not-specified"
tags: ["knowledge-graph", "knowledge-based-learning", "factuality"]
sources: ["src-paper-2025-biomedicine-survey"]
related: ["concept-knowledge-graph", "concept-knowledge-based-learning", "concept-factuality"]
official_url: "https://doi.org/10.1145/3711896.3736556"
updated_at: "2026-06-14"
one_line: "바이오·헬스케어에서 LLM과 KG를 결합하는 구축, 검색, 추론, 응용 연구를 정리한다."
---

# A Survey on Unifying Large Language Models and Knowledge Graphs for Biomedicine and Healthcare

> **저장 형식:** "A Survey on Unifying Large Language Models and Knowledge Graphs for Biomedicine and Healthcare", 2025 KDD, not-specified

## 한 줄 정의

바이오·헬스케어에서 LLM과 KG를 결합하는 구축, 검색, 추론, 응용 연구를 정리한다.

## 발표 및 출판 정보

- 학회: **KDD 2025**
- Track: **Main Proceedings**
- Presentation: **not-specified**
- 발표 유형 근거: 공식 세부 유형이 공개적으로 확인되지 않아 `not-specified`로 보존

## 연구 동기: 왜 이 연구가 필요한가?

이 연구의 출발점은 **LLM의 파라미터 기억만으로는 엔터티 사이의 명시적 관계와 출처를 안정적으로 추적하기 어렵다**는 점이다. 동시에 모델이 데이터에서 암묵적으로 학습한 지식은 최신성, 수정 가능성, 출처 측면에서 한계가 있다. 따라서 이 논문은 다음과 같은 연구 목표를 설정한다: **바이오·헬스케어에서 LLM과 KG를 결합하는 구축, 검색, 추론, 응용 연구를 정리한다.**

## 해결하려는 문제: 무엇이 어려운가?

핵심 문제는 **질문의 엔터티를 올바른 그래프 노드에 연결하고 필요한 관계 경로만 선택해야 한다**는 것이다. 이 과정에서는 추가로 외부 지식과 언어모델 표현을 정렬하면서 기존 언어 능력을 보존해야 한다. 즉, 단순히 답을 생성하는 것이 아니라 입력 지식에서 필요한 정보를 선택하고 그 선택이 최종 결과까지 어떻게 이어지는지를 다룬다.

## 제안 방법: 어떻게 해결하는가?

이 문헌은 새로운 단일 모델을 제안하기보다 관련 연구를 수집하고 비교하는 survey 또는 연구 지도에 가깝다. 고위험 도메인에서 provenance와 최신성, 전문 지식 통합의 중요성을 보여준다. 서로 다른 접근을 지식 표현, 추론 방식, 학습 신호, 평가 기준의 관점에서 배치해 연구 흐름과 남은 공백을 파악하게 한다.

## 방법의 동작 과정

- **범위 설정:** 다룰 지식 표현, 추론 문제, 모델 계열과 평가 범위를 정의한다.
- **방법 분류:** 기존 연구를 공통 기준에 따라 묶고 접근별 가정과 장점을 비교한다.
- **평가 비교:** 사용 데이터, 평가 지표, 적용 범위가 다른 결과를 같은 관점에서 해석한다.
- **연구 공백 도출:** 아직 충분히 검증되지 않은 조합과 후속 연구 질문을 정리한다.

## 핵심 기여

- 고위험 도메인에서 provenance와 최신성, 전문 지식 통합의 중요성을 보여준다.
- **지식 측면:** 구조화된 엔터티, 관계, 하위 그래프를 모델의 입력 또는 탐색 공간으로 사용한다.
- **추론 측면:** 외부 지식을 context, 학습 신호, adapter 또는 구조 제약으로 모델에 주입한다.

## 지식과 추론의 역할

이 논문은 **knowledge-graph, knowledge-based-learning, factuality** 관점에서 분류된다. 지식은 사실 저장소,
검색 공간, 학습 신호 또는 추론 제약으로 사용되고, LLM은 계획·선택·설명·생성을
담당한다.

## 한계 및 읽을 때 주의할 점

도메인 특화 survey이므로 일반 목적 KG reasoning 전체를 대체하지 않는다.

이 페이지의 설명은 공식 출판 링크와 catalog의 큐레이션 요약을 바탕으로 작성한다.
원문에 기록되지 않은 실험 수치나 세부 결과는 추정해서 추가하지 않는다.

## 관련 Wiki

- [[concept-knowledge-graph]]
- [[concept-knowledge-based-learning]]
- [[concept-factuality]]

## 출처

- [https://doi.org/10.1145/3711896.3736556](https://doi.org/10.1145/3711896.3736556)
- Source ID: `src-paper-2025-biomedicine-survey`
