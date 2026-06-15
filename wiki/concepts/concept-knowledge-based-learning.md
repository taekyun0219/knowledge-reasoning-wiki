---
id: "concept-knowledge-based-learning"
title: "Knowledge-Based Learning"
type: "concept"
status: "reviewed"
tags: ["knowledge-based-learning", "knowledge-integration"]
sources: []
related: ["concept-knowledge-graph", "concept-neuro-symbolic-reasoning", "concept-llm-reasoning"]
updated_at: "2026-06-14"
one_line: "외부 지식, 규칙, 온톨로지 또는 구조화된 관계를 학습 과정에 포함하는 접근이다."
---

# Knowledge-Based Learning

## 한 줄 정의

외부 지식, 규칙, 온톨로지 또는 구조화된 관계를 학습 과정에 포함하는 접근이다.

## 설명

Knowledge-Based Learning은 모델이 관측 데이터만으로 패턴을 학습하게 두지 않고, 외부 지식이나 규칙을 학습과 추론 과정에 명시적으로 포함하는 넓은 연구 영역이다. 외부 지식은 지식 그래프, 사전, 데이터베이스, 논리 규칙, 전문가가 작성한 제약조건, 검색된 문서 등 다양한 형태일 수 있다.

지식을 넣는 위치에 따라 접근법이 달라진다. 입력 단계에서는 prompt나 retrieval context로 제공하고, 학습 단계에서는 지식이 포함된 데이터, 보조 손실, 규칙 위반 penalty를 사용한다. 모델 내부에는 adapter나 별도 memory module로 저장할 수 있으며, 출력 단계에서는 verifier와 symbolic constraint로 결과를 검사할 수 있다.

## 핵심 구성 요소

- 지식 원천: 그래프, 문서, 규칙, 온톨로지, 전문가 데이터 등 학습에 사용할 외부 정보를 정한다.
- 지식 표현: 자연어, triple, embedding, 논리식처럼 모델이 처리할 수 있는 형태로 변환한다.
- 주입 위치: 입력, pre-training, fine-tuning, parameter-efficient module, inference 중 어디에 넣을지 결정한다.
- 학습 목표와 제약: 정답 손실뿐 아니라 관계 보존, 규칙 만족, 일관성 같은 목표를 사용한다.
- 갱신 및 검증 계층: 지식이 바뀌었을 때 재학습 범위와 충돌 처리 방법을 관리한다.

## 일반적인 동작 과정

- 문제에 필요한 지식 범위와 신뢰할 수 있는 원천을 선택한다.
- 지식을 모델 입력 또는 학습 목표에 맞는 표현으로 정규화한다.
- 학습이나 추론 단계에서 관련 지식을 검색하고 모델에 주입한다.
- 모델 출력이 지식 및 규칙과 일치하는지 평가하거나 수정한다.
- 새 지식과 오류 피드백을 반영하고 기존 파라미터 지식과의 충돌을 점검한다.

## LLM 연구와의 연결

LLM의 파라미터에는 많은 지식이 압축되어 있지만 최신성, 출처 추적, 정확한 수정이 어렵다. Knowledge-Based Learning은 필요한 지식을 외부에서 제공하거나 지식 일관성을 학습 신호로 사용해 이러한 한계를 보완한다. RAG는 inference-time 지식 주입, knowledge editing은 파라미터 지식 수정, KG-enhanced pre-training은 training-time 주입의 사례로 볼 수 있다.

## 주요 연구 쟁점

- 파라미터 지식과 외부 검색 지식이 충돌할 때 무엇을 우선할 것인가?
- 지식 주입이 실제 추론 향상인지 단순한 문장 암기인지 어떻게 구분할 것인가?
- 새 지식을 추가하면서 기존 능력을 잃는 catastrophic forgetting을 어떻게 줄일 것인가?
- 어떤 지식이 최종 예측에 영향을 주었는지 어떻게 설명하고 측정할 것인가?

## 한계와 주의점

- 외부 지식이 편향되거나 오래되면 모델이 그 오류를 더 강하게 학습할 수 있다.
- 서로 다른 지식 표현을 정렬하는 과정에서 의미가 손실될 수 있다.
- 대규모 재학습은 비용이 크고 작은 수정도 예상하지 못한 부작용을 만들 수 있다.
- 정확도 향상이 지식 자체 때문인지 추가 데이터와 계산량 때문인지 분리하기 어렵다.

## 관련

- [[concept-knowledge-graph]]
- [[concept-neuro-symbolic-reasoning]]
- [[concept-llm-reasoning]]
