---
id: "concept-knowledge-graph-completion"
title: "Knowledge Graph Completion"
type: "concept"
status: "reviewed"
tags: ["knowledge-graph-completion", "link-prediction"]
sources: []
related: ["concept-knowledge-graph", "concept-knowledge-based-learning"]
updated_at: "2026-06-14"
one_line: "불완전한 지식 그래프에서 누락된 엔터티 관계를 예측하는 작업이다."
---

# Knowledge Graph Completion

## 한 줄 정의

불완전한 지식 그래프에서 누락된 엔터티 관계를 예측하는 작업이다.

## 설명

Knowledge Graph Completion(KGC)은 관측된 triple을 바탕으로 누락된 head, relation, tail을 예측해 불완전한 그래프를 보완하는 작업이다. 대표적으로 (head, relation, ?)의 후보 엔터티를 순위화하는 link prediction으로 평가한다. 기존 방법은 translational embedding, tensor factorization, GNN, rule mining을 사용해 그래프 구조의 반복 패턴을 학습한다.

최근에는 LLM이 엔터티 설명, 관계 이름, 외부 상식을 활용해 구조만으로 구분하기 어려운 후보를 판단한다. 반대로 그래프 embedding은 후보 수를 빠르게 줄여 LLM의 비용을 낮출 수 있다. 따라서 구조 모델이 후보를 생성하고 LLM이 재순위화하거나 설명하는 hybrid KGC가 중요한 방향이다.

## 핵심 구성 요소

- 엔터티와 관계 표현: 그래프 구조, 텍스트 설명, 타입 정보를 vector 또는 token으로 표현한다.
- 후보 생성기: 누락 위치에 들어갈 수 있는 엔터티나 관계 후보를 제한한다.
- triple scoring 함수: 각 후보 사실의 가능성을 수치화한다.
- negative sampling: 관측되지 않은 triple 중 학습용 음성 예시를 구성한다.
- 순위화와 보정: 후보를 정렬하고 score의 신뢰도 또는 규칙 일관성을 검사한다.

## 일반적인 동작 과정

- 그래프를 학습, 검증, 테스트 triple로 분할하고 데이터 누수를 점검한다.
- 엔터티와 관계의 구조 및 텍스트 표현을 학습한다.
- 불완전한 triple에 대한 후보 엔터티 또는 관계를 생성한다.
- 후보를 score하고 타입, 규칙, 출처 제약으로 잘못된 예측을 걸러낸다.
- 높은 신뢰도의 예측을 사람 또는 외부 근거로 검증한 뒤 그래프에 반영한다.

## LLM 연구와의 연결

LLM은 엔터티의 자연어 설명과 관계 의미를 이해해 zero-shot 또는 few-shot 후보 판단을 수행할 수 있다. 특히 새 엔터티가 등장하는 inductive setting에서 텍스트 정보가 유용하다. 다만 LLM이 생성한 triple을 바로 사실로 등록하면 hallucination이 지식베이스에 고정되므로 구조 점수, 공식 출처, 규칙 검증이 함께 필요하다.

## 주요 연구 쟁점

- 학습 그래프에 없던 새 엔터티와 관계를 어떻게 정확히 예측할 것인가?
- 관측되지 않은 사실을 거짓으로 취급하는 negative sampling 편향을 어떻게 줄일 것인가?
- benchmark의 역관계나 중복 triple로 인한 데이터 누수를 어떻게 통제할 것인가?
- 예측 score를 실제 사실일 확률로 보정하고 자동 반영 기준을 어떻게 정할 것인가?

## 한계와 주의점

- open-world 환경에서는 미관측 triple이 거짓이라는 보장이 없어 학습 label이 불완전하다.
- 높은 ranking 성능이 실제 신규 사실 발견과 동일하지 않을 수 있다.
- LLM 상식은 특정 시점의 사실과 충돌하거나 존재하지 않는 관계를 만들 수 있다.
- 자동 completion 결과를 검증 없이 추가하면 그래프 오염이 누적된다.

## 관련

- [[concept-knowledge-graph]]
- [[concept-knowledge-based-learning]]
