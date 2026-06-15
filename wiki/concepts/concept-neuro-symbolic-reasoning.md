---
id: "concept-neuro-symbolic-reasoning"
title: "Neuro-Symbolic Reasoning"
type: "concept"
status: "reviewed"
tags: ["neuro-symbolic", "symbolic-reasoning", "verification"]
sources: []
related: ["concept-knowledge-based-learning", "concept-llm-reasoning", "concept-factuality"]
updated_at: "2026-06-14"
one_line: "신경망의 표현 능력과 규칙·논리·그래프 같은 기호적 구조를 결합하는 추론 방식이다."
---

# Neuro-Symbolic Reasoning

## 한 줄 정의

신경망의 표현 능력과 규칙·논리·그래프 같은 기호적 구조를 결합하는 추론 방식이다.

## 설명

Neuro-Symbolic Reasoning은 신경망의 표현 학습과 기호 시스템의 명시적 규칙, 논리, 검색, 실행 능력을 결합한다. 신경 모델은 모호한 언어와 대규모 비정형 데이터를 처리하는 데 강하지만 정확한 규칙 적용과 보장이 어렵다. Symbolic solver는 명시된 규칙을 일관되게 실행하고 proof를 남길 수 있지만 symbol grounding과 예외 처리에 약하다.

결합 방식은 느슨한 pipeline부터 end-to-end differentiable architecture까지 다양하다. LLM이 텍스트를 논리식이나 프로그램으로 변환하고 외부 solver가 실행하는 방식, solver 결과를 LLM이 자연어로 설명하는 방식, 학습 손실에 논리 제약을 넣는 방식이 대표적이다.

## 핵심 구성 요소

- 신경 표현기: 텍스트와 관측을 embedding 또는 후보 symbol로 변환한다.
- 기호 지식베이스: 사실, 타입, 규칙, 논리 제약을 명시적으로 저장한다.
- 실행기 또는 solver: 규칙 적용, theorem proving, program execution을 수행한다.
- 신경-기호 인터페이스: 자연어와 symbol 사이의 매핑과 불확실성을 관리한다.
- 검증 및 설명 계층: 실행 결과, proof, 위반 규칙을 최종 답과 연결한다.

## 일반적인 동작 과정

- 자연어 입력에서 엔터티, 관계, 조건을 추출해 symbol로 변환한다.
- 관련 사실과 규칙을 지식베이스에서 선택한다.
- symbolic executor가 규칙, 논리식, 프로그램을 실행한다.
- 실행 실패나 모순을 신경 모델에 피드백해 표현 또는 계획을 수정한다.
- 검증된 결과와 proof를 사용해 사람이 읽을 수 있는 답을 생성한다.

## LLM 연구와의 연결

LLM은 자연어와 symbolic representation 사이를 번역하고 필요한 규칙이나 프로그램 후보를 생성할 수 있다. Solver는 LLM이 만든 후보가 실행 가능한지, 제약을 만족하는지 검사한다. 이 조합은 수학, 코드, KGQA, 규정 준수처럼 정확한 실행과 근거가 중요한 문제에서 특히 유용하다.

## 주요 연구 쟁점

- 언어의 모호한 개념을 정확한 symbol과 규칙에 어떻게 grounding할 것인가?
- 불확실한 신경 예측과 이진적인 논리 판정을 어떻게 함께 다룰 것인가?
- LLM이 생성한 proof나 프로그램이 실제 실행 과정과 일치하는지 어떻게 보장할 것인가?
- 대규모 규칙 집합에서 필요한 규칙만 효율적으로 검색할 수 있는가?

## 한계와 주의점

- 초기 symbol grounding이 틀리면 solver는 잘못된 입력을 일관되게 처리할 뿐이다.
- 사람이 작성한 규칙은 예외와 새로운 상황에 취약하고 유지 비용이 크다.
- 복잡한 proof search는 조합적으로 증가해 대규모 문제에서 느려질 수 있다.
- 신경 모듈과 기호 모듈 사이의 오류 책임을 분리해 진단하기 어렵다.

## 관련

- [[concept-knowledge-based-learning]]
- [[concept-llm-reasoning]]
- [[concept-factuality]]
