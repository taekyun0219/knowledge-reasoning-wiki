---
id: "concept-factuality"
title: "Factuality and Traceability"
type: "concept"
status: "reviewed"
tags: ["factuality", "hallucination", "traceability"]
sources: []
related: ["concept-graph-rag", "concept-neuro-symbolic-reasoning", "concept-llm-reasoning"]
updated_at: "2026-06-14"
one_line: "생성된 답변이 근거 사실과 일치하고 그 근거를 추적할 수 있는 성질이다."
---

# Factuality and Traceability

## 한 줄 정의

생성된 답변이 근거 사실과 일치하고 그 근거를 추적할 수 있는 성질이다.

## 설명

Factuality는 생성된 주장과 검증 가능한 외부 사실의 일치 정도를 의미한다. Traceability는 그 주장이 어떤 문서, 데이터, 그래프 triple, 실행 결과에서 나왔는지 역추적할 수 있는 성질이다. 답이 사실과 맞더라도 제시한 출처가 그 주장을 지지하지 않으면 attribution은 실패한 것이므로 정확도, 근거 충실성, 출처 추적을 구분해야 한다.

LLM hallucination은 외부 세계와 다른 사실을 만드는 external hallucination과 제공된 context를 왜곡하는 intrinsic hallucination으로 나눌 수 있다. 이를 줄이려면 답변을 원자적 claim으로 분해하고, 각 claim에 관련 근거가 있는지 검색한 뒤, entailment와 시간 유효성을 확인하고, 확인되지 않은 부분은 불확실하다고 표시해야 한다.

## 핵심 구성 요소

- 신뢰할 수 있는 source: 공식 문서, 검증된 KG, 원문처럼 주장 확인에 사용할 근거를 관리한다.
- claim 분해기: 긴 답변을 독립적으로 검증 가능한 원자적 주장으로 나눈다.
- 검색 품질: 각 claim을 지지하거나 반박하는 근거를 높은 recall과 precision으로 찾는다.
- 검증기: 근거가 claim을 entail, contradict, 또는 support하지 않는지 판단한다.
- 인용과 provenance: 최종 문장과 source ID, 문서 위치, 시점, 버전을 연결한다.

## 일반적인 동작 과정

- 생성하려는 답을 검증 가능한 개별 claim으로 나눈다.
- 각 claim에 대해 KG, Wiki, 원문에서 관련 근거를 검색한다.
- 근거와 claim의 의미적 일치, 출처 신뢰도, 시간 유효성을 검사한다.
- 상충하거나 근거가 부족한 claim은 제거하거나 불확실성을 명시한다.
- 최종 답에 실제로 사용한 근거와 source ID를 연결하고 변경을 모니터링한다.

## LLM 연구와의 연결

Knowledge Graph는 엔터티와 관계 경로를 명시적으로 제공해 claim-level 검증과 provenance 기록에 유리하다. RAG와 Wiki Agent는 답변 전에 외부 근거를 검색하고, LLM은 그 근거를 읽어 자연어 답을 만든다. 핵심은 인용을 붙이는 것 자체가 아니라 인용된 source가 바로 앞의 구체적 주장을 실제로 지지하는지 확인하는 것이다.

## 주요 연구 쟁점

- 인용이 존재하는지보다 인용이 실제 claim을 지지하는지를 어떻게 자동 평가할 것인가?
- 서로 신뢰할 만한 출처가 상충할 때 답과 불확실성을 어떻게 표현할 것인가?
- 시간에 따라 변하는 사실에서 평가 기준일과 최신성을 어떻게 통제할 것인가?
- 모델의 confidence와 실제 정답 확률을 어떻게 calibration할 것인가?

## 한계와 주의점

- 관련 있어 보이는 인용도 구체적 주장을 지지하지 않을 수 있다.
- KG와 검색 corpus가 불완전하면 참인 주장도 근거 없음으로 판정될 수 있다.
- 생성기와 검증기가 비슷한 모델이면 같은 편향과 오류를 공유할 수 있다.
- 사실 정확성만으로 가치 판단, 해석, 인과 설명의 타당성까지 보장할 수 없다.

## 관련

- [[concept-graph-rag]]
- [[concept-neuro-symbolic-reasoning]]
- [[concept-llm-reasoning]]
