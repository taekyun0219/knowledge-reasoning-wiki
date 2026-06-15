---
id: "concept-llm-reasoning"
title: "LLM Reasoning"
type: "concept"
status: "reviewed"
tags: ["llm", "reasoning", "chain-of-thought"]
sources: []
related: ["concept-agentic-planning", "concept-neuro-symbolic-reasoning", "concept-factuality"]
updated_at: "2026-06-14"
one_line: "언어모델이 중간 상태, 계획, 후보 경로 또는 검증 단계를 사용해 복합 문제를 해결하는 과정이다."
---

# LLM Reasoning

## 한 줄 정의

언어모델이 중간 상태, 계획, 후보 경로 또는 검증 단계를 사용해 복합 문제를 해결하는 과정이다.

## 설명

LLM Reasoning은 질문과 답 사이에 필요한 중간 상태를 만들고, 문제를 하위 문제로 나누며, 여러 후보 중 더 타당한 경로를 선택하는 능력을 다룬다. 단순 생성은 다음 token의 개연성을 높이는 데 집중하지만 reasoning 연구는 계산 과정, 계획, 검증, 도구 호출, 정지 조건까지 포함한다.

대표 방법에는 Chain-of-Thought, self-consistency, least-to-most prompting, tree 또는 graph search, program generation, verifier-guided decoding, test-time scaling이 있다. 다만 모델이 작성한 자연어 중간 과정이 실제 내부 계산을 충실히 반영한다는 보장은 없으므로 정답 정확도와 reasoning faithfulness를 구분해야 한다.

## 핵심 구성 요소

- 문제 상태 표현: 현재 알려진 사실, 목표, 제약조건을 명확하게 표현한다.
- 문제 분해와 계획: 복합 질문을 해결 가능한 하위 단계와 순서로 나눈다.
- 추론 전이 또는 행동: 다음 생각, 관계 탐색, 계산, 도구 호출 중 하나를 선택한다.
- 후보 평가기: self-consistency, reward model, verifier로 후보 경로를 비교한다.
- 정지 조건과 답변 합성: 충분한 근거가 모였는지 판단하고 최종 답을 구성한다.

## 일반적인 동작 과정

- 질문의 목표, 입력 정보, 제약조건을 파악한다.
- 문제를 하위 질문이나 검색·계산 단계로 분해한다.
- 하나 이상의 추론 후보를 생성하고 필요하면 외부 지식이나 도구를 호출한다.
- 후보의 논리적 일관성, 근거 일치, 실행 결과를 평가한다.
- 가장 신뢰할 수 있는 경로를 사용해 답을 만들고 불확실성과 근거를 표시한다.

## LLM 연구와의 연결

지식 그래프와 검색 도구는 LLM reasoning을 실제 사실에 grounding하는 역할을 한다. LLM이 자유롭게 모든 중간 사실을 생성하게 하는 대신, 그래프의 관계 후보를 선택하거나 실행 가능한 query를 만들게 하면 탐색 공간과 오류를 줄일 수 있다. 반대로 LLM은 그래프 검색이 놓치기 쉬운 자연어 표현과 질문 의도를 해석한다.

## 주요 연구 쟁점

- 더 긴 Chain-of-Thought가 언제 성능을 높이고 언제 오류를 누적하는가?
- 자연어 reasoning trace가 실제 모델의 결정 원인을 충실하게 설명하는가?
- 추론 시간 계산량을 늘릴 때 정확도와 비용 사이의 최적점은 어디인가?
- 정답을 모르는 상황에서도 신뢰할 수 있는 verifier를 어떻게 학습할 것인가?

## 한계와 주의점

- 그럴듯한 중간 설명이 사실이나 논리를 보장하지 않으며 사후 합리화일 수 있다.
- 여러 후보 생성과 검증은 latency와 token 비용을 크게 증가시킨다.
- prompt 표현과 예시 순서에 따라 reasoning 품질이 민감하게 달라질 수 있다.
- 외부 근거 없이 긴 추론만 수행하면 hallucination이 단계마다 누적될 수 있다.

## 관련

- [[concept-agentic-planning]]
- [[concept-neuro-symbolic-reasoning]]
- [[concept-factuality]]
