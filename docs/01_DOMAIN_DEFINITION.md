# 지식 도메인 정의

## 도메인명

**Knowledge-Enhanced LLM Reasoning**

이 프로젝트는 지식 그래프와 구조화된 외부 지식을 사용해 대규모 언어모델의
검색, 추론, 검증, 설명 가능성을 개선하는 연구를 정리하는 LLM Wiki이다.

## 선택 이유

Knowledge Graph, Knowledge-based Learning, LLM Reasoning은 서로 분리된 주제가
아니다. 최근 연구에서는 LLM이 지식 그래프를 탐색하는 에이전트가 되거나,
그래프 구조가 검색 경로와 추론 계획을 제한하거나, LLM이 지식 그래프의 구축과
완성을 지원한다. 이 교차 영역은 대학원 연구 주제로 확장하기 좋고, 논문 간
관계를 Wiki와 그래프로 표현하기에도 적합하다.

## 포함 범위

- Knowledge Graph Construction and Completion
- Knowledge-based Learning
- KGQA and Multi-hop Reasoning
- GraphRAG and Knowledge Retrieval
- Neuro-symbolic and Verifiable Reasoning
- Temporal Knowledge Graph Reasoning
- Agentic Planning over Structured Knowledge

## 제외 범위

- 구조화된 지식과 무관한 일반 챗봇 연구
- 지식 또는 추론과 연결되지 않는 순수 그래프 분류
- 출판 상태와 출처를 확인할 수 없는 문헌

## 문헌 범위

2022년부터 2026년 6월 14일까지 공개된 문헌을 대상으로 한다. 대상 학회는
ICLR, ICML, KDD, NeurIPS, AAAI, CIKM, EMNLP, ACL, EACL, The Web
Conference(WWW)이다. 2026년은 proceedings 또는 공식 DOI 페이지가 공개된
논문만 포함한다.

## 발표 유형

학회 공식 페이지에서 확인되는 경우 `poster`, `spotlight`, `highlight`, `oral`을
기록한다. 학회가 해당 등급을 운영하지 않거나 공개 메타데이터에서 확인할 수 없는
경우에는 추정하지 않고 `not-specified`로 표시한다. Track은 `Main Research`,
`Findings`, `Companion`, `Demo`, `Tutorial`처럼 별도 필드로 관리한다.

## 분류

- `core`: KG와 LLM reasoning을 직접 결합
- `adjacent`: 구축, 완성, 검색, 평가 등 핵심 연구를 지원
- `background`: KG 기반 연구를 이해하는 데 필요한 일반 LLM reasoning
