---
id: "concept-graph-rag"
title: "GraphRAG"
type: "concept"
status: "reviewed"
tags: ["graph-rag", "retrieval-augmented-generation"]
sources: []
related: ["concept-knowledge-graph", "concept-kgqa", "concept-factuality"]
updated_at: "2026-06-14"
one_line: "그래프 구조를 활용해 관련 근거를 검색하고 LLM 생성에 공급하는 RAG 접근이다."
---

# GraphRAG

## 한 줄 정의

그래프 구조를 활용해 관련 근거를 검색하고 LLM 생성에 공급하는 RAG 접근이다.

## 설명

GraphRAG는 문서 chunk를 독립적으로 검색하는 일반적인 vector RAG와 달리 엔터티, 문서, 사건, 개념 사이의 연결을 그래프로 구성하고 그 구조를 검색에 사용한다. 질문과 직접 유사한 문서뿐 아니라 연결된 이웃, multi-hop 경로, community, 관련 subgraph를 함께 가져올 수 있어 전역적 관계나 여러 문서에 흩어진 근거를 다루기 좋다.

그래프는 기존 Knowledge Graph일 수도 있고 문서에서 자동 추출한 entity-relation graph, citation graph, heterogeneous graph일 수도 있다. 검색된 subgraph는 그대로 LLM에 넣기보다 중요한 노드와 경로를 선택하고 자연어 또는 triple 형태로 직렬화해 context budget에 맞춰야 한다.

## 핵심 구성 요소

- 그래프 구축기: 문서에서 엔터티와 관계를 추출하거나 기존 KG와 문서를 연결한다.
- 그래프 인덱스: 노드 embedding, adjacency, community, 요약 등 검색용 구조를 만든다.
- 질문 매핑기: 질문을 seed entity, topic, relation intent에 연결한다.
- 하위 그래프 검색기: 이웃, 경로, random walk, community 단위로 근거를 선택한다.
- 컨텍스트 압축 및 생성기: 검색 결과를 예산 안에서 정리하고 답과 인용을 생성한다.

## 일반적인 동작 과정

- 원본 문서를 분할하고 엔터티, 관계, 문서 출처를 추출한다.
- 중복 엔터티를 정규화하고 그래프 및 검색 인덱스를 구축한다.
- 사용자 질문을 seed 노드와 검색 의도로 변환한다.
- 관련 subgraph를 검색하고 중요도가 낮거나 중복된 근거를 제거한다.
- 정리된 경로와 원문을 LLM에 제공해 답변과 출처를 생성한다.

## LLM 연구와의 연결

LLM은 그래프 구축 시 관계를 추출하고, 질문에서 시작 노드를 찾고, 검색된 subgraph를 설명하는 역할을 할 수 있다. GraphRAG는 특히 LLM이 직접 알기 어려운 조직 내부 문서나 최신 자료에서 관계 기반 근거를 제공한다. 실전에서는 vector retrieval과 graph traversal을 함께 사용해 의미 유사성과 구조적 연결을 보완하는 hybrid 방식이 많다.

## 주요 연구 쟁점

- 자동 추출 그래프의 오류를 검색 단계에서 어떻게 감지하고 완화할 것인가?
- local neighborhood와 global community summary 중 어떤 범위를 질문별로 선택할 것인가?
- vector 검색과 graph 검색의 결과를 어떤 기준으로 결합하고 순위화할 것인가?
- GraphRAG의 향상을 검색 품질, 생성 품질, 인용 정확도로 어떻게 분리 평가할 것인가?

## 한계와 주의점

- 그래프 구축과 정규화가 일반 RAG보다 복잡하고 초기 비용이 크다.
- 원문 추출 오류가 그래프 연결을 거쳐 여러 답변에 반복적으로 영향을 줄 수 있다.
- 노드가 과도하게 연결되면 관련 없는 subgraph가 커지고 context가 오염된다.
- 문서가 자주 바뀌는 환경에서는 그래프와 요약, 인덱스를 함께 갱신해야 한다.

## 관련

- [[concept-knowledge-graph]]
- [[concept-kgqa]]
- [[concept-factuality]]
