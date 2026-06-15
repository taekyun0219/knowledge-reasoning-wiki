---
id: "concept-agentic-planning"
title: "Agentic Planning over Knowledge"
type: "concept"
status: "reviewed"
tags: ["agent", "planning", "graph-search"]
sources: []
related: ["concept-llm-reasoning", "concept-kgqa", "concept-knowledge-graph"]
updated_at: "2026-06-14"
one_line: "LLM Agent가 검색, 행동, 평가, 수정 단계를 반복하며 지식 공간을 탐색하는 방식이다."
---

# Agentic Planning over Knowledge

## 한 줄 정의

LLM Agent가 검색, 행동, 평가, 수정 단계를 반복하며 지식 공간을 탐색하는 방식이다.

## 설명

Agentic Planning over Knowledge는 LLM Agent가 목표를 한 번의 생성으로 해결하지 않고 관찰, 계획, 행동, 평가, 수정 단계를 반복하며 외부 지식 공간을 탐색하는 방식이다. Agent는 현재 상태와 남은 목표를 기억하고, 검색 query, 그래프 관계 선택, 도구 호출, 답변 검증 같은 행동 중 다음 행동을 결정한다.

정적 계획은 처음 만든 단계들을 순서대로 실행하지만, 적응형 계획은 검색 결과나 실패를 관찰해 경로를 바꾼다. 지식 그래프에서는 시작 엔터티에서 어떤 relation을 따라갈지 선택하고, 여러 경로를 beam 또는 tree search로 비교하며, 답을 뒷받침하는 충분한 근거가 모이면 종료한다.

## 핵심 구성 요소

- 목표와 상태: 해결할 질문, 현재 확보한 사실, 남은 하위 목표를 관리한다.
- 행동 공간: 검색, graph traversal, 계산, API 호출, 사용자 질문 같은 도구를 정의한다.
- planner: 다음 행동 또는 여러 단계 계획을 생성하고 우선순위를 정한다.
- memory: 이전 관찰, 실패, 선택한 경로를 저장해 반복을 줄인다.
- verifier와 종료 조건: 근거 충분성, 모순, 비용 한도를 검사한다.

## 일반적인 동작 과정

- 사용자 목표와 성공 조건, 사용할 수 있는 도구를 확인한다.
- 문제를 하위 목표로 나누고 초기 행동 계획을 세운다.
- 검색이나 그래프 탐색 도구를 실행하고 결과를 관찰한다.
- 결과의 충분성과 오류를 평가해 다음 계획을 유지하거나 수정한다.
- 종료 조건을 만족하면 답, 근거, 수행한 핵심 행동을 정리한다.

## LLM 연구와의 연결

LLM은 자연어 목표를 행동 계획으로 변환하고 도구의 입력을 생성하는 controller 역할을 한다. KG와 문서 검색은 Agent가 관찰할 외부 환경이며, verifier는 자유 생성된 판단을 실제 근거와 비교한다. MCP는 이러한 검색과 읽기 도구를 표준 인터페이스로 제공하지만, 계획과 의사결정 자체는 Agent의 책임이다.

## 주요 연구 쟁점

- 장기 작업에서 어느 행동이 최종 성공에 기여했는지 credit을 어떻게 할당할 것인가?
- 반복 loop, 불필요한 도구 호출, 조기 종료를 어떻게 탐지할 것인가?
- 실패 원인이 검색, 계획, 도구, 지식 부족 중 어디에 있는지 어떻게 진단할 것인가?
- 정확도와 latency, token, API 비용을 함께 고려한 행동 정책을 어떻게 학습할 것인가?

## 한계와 주의점

- 초기 계획 오류와 잘못된 관찰이 여러 단계에 걸쳐 누적될 수 있다.
- 외부 문서의 prompt injection이나 위험한 도구 입력에 대한 권한 통제가 필요하다.
- 동일 질문에도 실행 경로가 달라져 재현성과 테스트가 어려울 수 있다.
- 과도한 탐색은 답의 품질보다 비용과 지연만 증가시킬 수 있다.

## 관련

- [[concept-llm-reasoning]]
- [[concept-kgqa]]
- [[concept-knowledge-graph]]
