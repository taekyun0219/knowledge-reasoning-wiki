---
id: "paper-2026-www-open-world-kg-rag"
title: "Towards Open-World Retrieval-Augmented Generation on Knowledge Graph: A Multi-Agent Collaboration Framework"
type: "paper"
status: "reviewed"
year: 2026
venue: "WWW"
tier: "core"
track: "Main Research"
presentation_type: "not-specified"
tags: ["graph-rag", "agentic-planning", "knowledge-graph", "factuality"]
sources: ["src-paper-2026-www-open-world-kg-rag"]
related: ["concept-graph-rag", "concept-agentic-planning", "concept-knowledge-graph", "concept-factuality"]
official_url: "https://doi.org/10.1145/3774904.3792389"
updated_at: "2026-06-14"
one_line: "open-world KG에서 여러 agent가 검색·검증·생성을 분담하는 RAG framework다."
---

# Towards Open-World Retrieval-Augmented Generation on Knowledge Graph: A Multi-Agent Collaboration Framework

> **저장 형식:** "Towards Open-World Retrieval-Augmented Generation on Knowledge Graph: A Multi-Agent Collaboration Framework", 2026 WWW, not-specified

## 한 줄 정의

open-world KG에서 여러 agent가 검색·검증·생성을 분담하는 RAG framework다.

## 발표 및 출판 정보

- 학회: **WWW 2026**
- Track: **Main Research**
- Presentation: **not-specified**
- 발표 유형 근거: 공식 세부 유형이 공개적으로 확인되지 않아 `not-specified`로 보존

## 연구 동기: 왜 이 연구가 필요한가?

이 연구의 출발점은 **독립적인 문서 유사도 검색은 여러 문서와 엔터티에 흩어진 연결 근거를 놓칠 수 있다**는 점이다. 동시에 검색 결과를 한 번 읽는 방식은 실패를 관찰하고 경로를 수정해야 하는 장기 문제에 부족하다. 따라서 이 논문은 다음과 같은 연구 목표를 설정한다: **open-world KG에서 여러 agent가 검색·검증·생성을 분담하는 RAG framework다.**

## 해결하려는 문제: 무엇이 어려운가?

핵심 문제는 **질문에 필요한 다단계 연결을 보존하면서 LLM의 context 크기에 맞는 근거만 가져와야 한다**는 것이다. 이 과정에서는 추가로 현재 상태에 맞는 다음 검색·탐색 행동을 선택하고 불필요한 반복을 피해야 한다. 즉, 단순히 답을 생성하는 것이 아니라 입력 지식에서 필요한 정보를 선택하고 그 선택이 최종 결과까지 어떻게 이어지는지를 다룬다.

## 제안 방법: 어떻게 해결하는가?

불완전하고 변화하는 지식 환경에서 multi-agent collaboration으로 증거를 보완한다. 구체적으로는 그래프 이웃, 경로, community 또는 하위 그래프를 검색해 생성 context로 제공한다. 여기에 계획, 행동, 관찰, 평가, 수정의 반복 loop로 지식 공간을 탐색한다는 설계를 결합해, 자유 생성만 사용하는 경우보다 검색 또는 추론 범위를 명시적으로 제한한다.

## 방법의 동작 과정

- **입력과 지식 준비:** 질문과 관련된 그래프 경로 또는 하위 그래프를 검색하고 중복 근거를 압축한다.
- **핵심 처리:** 현재 근거의 충분성을 평가하고 다음 검색 또는 탐색 행동을 계획한다.
- **추론 및 선택:** 질문의 엔터티를 KG에 연결하고 관련 관계와 하위 그래프를 구성한다.
- **출력과 검증:** 선택된 근거 또는 실행 결과를 바탕으로 답을 만들고 실패 가능성을 점검한다.

## 핵심 기여

- 불완전하고 변화하는 지식 환경에서 multi-agent collaboration으로 증거를 보완한다.
- **지식 측면:** 그래프 이웃, 경로, community 또는 하위 그래프를 검색해 생성 context로 제공한다.
- **추론 측면:** 계획, 행동, 관찰, 평가, 수정의 반복 loop로 지식 공간을 탐색한다.

## 지식과 추론의 역할

이 논문은 **graph-rag, agentic-planning, knowledge-graph, factuality** 관점에서 분류된다. 지식은 사실 저장소,
검색 공간, 학습 신호 또는 추론 제약으로 사용되고, LLM은 계획·선택·설명·생성을
담당한다.

## 한계 및 읽을 때 주의할 점

agent 간 오류 전파, 충돌 해결, 추가 호출 비용이 운영 복잡도를 높인다.

이 페이지의 설명은 공식 출판 링크와 catalog의 큐레이션 요약을 바탕으로 작성한다.
원문에 기록되지 않은 실험 수치나 세부 결과는 추정해서 추가하지 않는다.

## 관련 Wiki

- [[concept-graph-rag]]
- [[concept-agentic-planning]]
- [[concept-knowledge-graph]]
- [[concept-factuality]]

## 출처

- [https://doi.org/10.1145/3774904.3792389](https://doi.org/10.1145/3774904.3792389)
- Source ID: `src-paper-2026-www-open-world-kg-rag`
