---
id: "concept-kgqa"
title: "Knowledge Graph Question Answering"
type: "concept"
status: "reviewed"
tags: ["kgqa", "question-answering", "multi-hop"]
sources: []
related: ["concept-knowledge-graph", "concept-llm-reasoning", "concept-agentic-planning"]
updated_at: "2026-06-14"
one_line: "자연어 질문을 지식 그래프의 엔터티, 관계, 경로와 연결해 답을 찾는 문제다."
---

# Knowledge Graph Question Answering

## 한 줄 정의

자연어 질문을 지식 그래프의 엔터티, 관계, 경로와 연결해 답을 찾는 문제다.

## 설명

Knowledge Graph Question Answering(KGQA)은 자연어 질문을 지식 그래프의 엔터티, 관계, 제약조건과 연결한 뒤 그래프에서 답을 실행 가능한 형태로 찾는 문제다. 질문이 한 관계만 요구하면 single-hop, 여러 관계와 조건을 거치면 multi-hop 또는 complex KGQA로 분류한다. 시간, 수량, 비교, 부정 조건이 포함되면 별도의 논리 처리가 필요하다.

전통적 KGQA는 semantic parsing으로 질문을 SPARQL 같은 형식 질의로 변환하거나 후보 경로를 점수화했다. 최근에는 LLM이 엔터티 연결, 관계 계획, query 생성, 그래프 탐색, 결과 설명을 담당한다. 좋은 시스템은 최종 답뿐 아니라 실행한 query나 근거 경로도 함께 보존한다.

## 핵심 구성 요소

- 질문 이해기: 질문의 의도, 답 타입, 조건, 시간 표현을 분석한다.
- 엔터티 연결기: 자연어 mention을 그래프의 정확한 엔터티 ID에 매핑한다.
- 관계 및 경로 계획기: 답에 도달할 관계 또는 query 구조를 선택한다.
- 그래프 실행기: 생성된 query나 traversal을 실제 KG에서 실행한다.
- 답변 순위화와 검증기: 여러 결과를 비교하고 자연어 답과 근거를 만든다.

## 일반적인 동작 과정

- 질문을 정규화하고 필요한 답의 타입과 제약조건을 찾는다.
- 질문 속 엔터티를 후보 그래프 노드에 연결한다.
- 관련 관계, 논리식, multi-hop 경로 후보를 생성한다.
- 그래프에서 query를 실행하고 후보 답을 수집한다.
- 질문과 실행 결과의 일치도를 검증한 뒤 답과 근거 경로를 제시한다.

## LLM 연구와의 연결

LLM은 다양한 질문 표현을 이해하고 익숙하지 않은 스키마 설명을 읽어 query를 생성하는 데 강점이 있다. 그러나 전체 KG를 prompt에 넣을 수 없으므로 schema retrieval, relation pruning, execution feedback가 필요하다. 실행 결과가 비어 있거나 오류가 날 때 LLM이 query를 수정하는 iterative KGQA도 주요 흐름이다.

## 주요 연구 쟁점

- 학습 때 보지 못한 엔터티와 관계 스키마에도 어떻게 일반화할 것인가?
- multi-hop 경로 탐색에서 불필요한 관계를 줄이면서 정답 경로를 보존할 수 있는가?
- 최종 답이 맞더라도 잘못된 경로를 사용한 경우를 어떻게 탐지할 것인가?
- 불완전한 KG에서 문서 검색이나 LLM 상식을 언제 보조적으로 사용할 것인가?

## 한계와 주의점

- 엔터티 연결 단계가 틀리면 이후 query와 답변이 모두 잘못될 가능성이 높다.
- 그래프에 정답 사실이 없으면 정상적인 query도 답을 반환하지 못한다.
- 복잡한 query 실행과 반복 수정은 endpoint latency와 비용을 증가시킨다.
- 정답 문자열 정확도만으로는 추론 경로와 근거의 충실성을 평가하기 어렵다.

## 관련

- [[concept-knowledge-graph]]
- [[concept-llm-reasoning]]
- [[concept-agentic-planning]]
