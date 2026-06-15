---
id: "paper-2024-right-for-right-reasons"
title: "Right for Right Reasons: Large Language Models for Verifiable Commonsense Knowledge Graph Question Answering"
type: "paper"
status: "reviewed"
year: 2024
venue: "EMNLP"
tier: "core"
track: "Main Conference"
presentation_type: "not-specified"
tags: ["kgqa", "factuality", "neuro-symbolic-reasoning"]
sources: ["src-paper-2024-right-for-right-reasons"]
related: ["concept-kgqa", "concept-factuality", "concept-neuro-symbolic-reasoning"]
official_url: "https://doi.org/10.18653/v1/2024.emnlp-main.378"
updated_at: "2026-06-14"
one_line: "정답 정확도뿐 아니라 commonsense KG의 올바른 근거 경로를 사용했는지 평가한다."
---

# Right for Right Reasons: Large Language Models for Verifiable Commonsense Knowledge Graph Question Answering

> **저장 형식:** "Right for Right Reasons: Large Language Models for Verifiable Commonsense Knowledge Graph Question Answering", 2024 EMNLP, not-specified

## 한 줄 정의

정답 정확도뿐 아니라 commonsense KG의 올바른 근거 경로를 사용했는지 평가한다.

## 발표 및 출판 정보

- 학회: **EMNLP 2024**
- Track: **Main Conference**
- Presentation: **not-specified**
- 발표 유형 근거: 공식 세부 유형이 공개적으로 확인되지 않아 `not-specified`로 보존

## 연구 동기: 왜 이 연구가 필요한가?

이 연구의 출발점은 **자연어 질문과 KG의 엔터티·관계 표현 사이에는 형식과 의미의 차이가 있다**는 점이다. 동시에 정답처럼 보이는 문장도 실제 근거와 일치하지 않거나 출처를 추적할 수 없을 수 있다. 따라서 이 논문은 다음과 같은 연구 목표를 설정한다: **정답 정확도뿐 아니라 commonsense KG의 올바른 근거 경로를 사용했는지 평가한다.**

## 해결하려는 문제: 무엇이 어려운가?

핵심 문제는 **질문을 실행 가능한 관계 경로나 query로 바꾸고 multi-hop 답을 찾아야 한다**는 것이다. 이 과정에서는 추가로 생성된 claim이 검색 근거와 일치하는지 확인하고 잘못된 경로를 차단해야 한다. 즉, 단순히 답을 생성하는 것이 아니라 입력 지식에서 필요한 정보를 선택하고 그 선택이 최종 결과까지 어떻게 이어지는지를 다룬다.

## 제안 방법: 어떻게 해결하는가?

LLM KGQA에서 answer correctness와 reasoning faithfulness를 분리해 본다. 구체적으로는 엔터티 연결, 관계 선택, 경로 탐색, query 실행을 결합해 답을 찾는다. 여기에 근거 검색, claim 검증, 경로 제약, self-correction 또는 출처 추적을 사용한다는 설계를 결합해, 자유 생성만 사용하는 경우보다 검색 또는 추론 범위를 명시적으로 제한한다.

## 방법의 동작 과정

- **입력과 지식 준비:** 질문 의도와 답 타입을 분석해 엔터티 및 관계 후보를 선택한다.
- **핵심 처리:** 후보 답과 근거의 일치 여부를 검증하고 확인되지 않은 내용을 제거한다.
- **추론 및 선택:** 언어 입력을 규칙이나 프로그램 형태로 변환하고 symbolic 실행 결과를 확인한다.
- **출력과 검증:** 선택된 근거 또는 실행 결과를 바탕으로 답을 만들고 실패 가능성을 점검한다.

## 핵심 기여

- LLM KGQA에서 answer correctness와 reasoning faithfulness를 분리해 본다.
- **지식 측면:** 엔터티 연결, 관계 선택, 경로 탐색, query 실행을 결합해 답을 찾는다.
- **추론 측면:** 근거 검색, claim 검증, 경로 제약, self-correction 또는 출처 추적을 사용한다.

## 지식과 추론의 역할

이 논문은 **kgqa, factuality, neuro-symbolic-reasoning** 관점에서 분류된다. 지식은 사실 저장소,
검색 공간, 학습 신호 또는 추론 제약으로 사용되고, LLM은 계획·선택·설명·생성을
담당한다.

## 한계 및 읽을 때 주의할 점

검증 가능한 gold path가 없는 개방형 질문에는 적용이 어렵다.

이 페이지의 설명은 공식 출판 링크와 catalog의 큐레이션 요약을 바탕으로 작성한다.
원문에 기록되지 않은 실험 수치나 세부 결과는 추정해서 추가하지 않는다.

## 관련 Wiki

- [[concept-kgqa]]
- [[concept-factuality]]
- [[concept-neuro-symbolic-reasoning]]

## 출처

- [https://doi.org/10.18653/v1/2024.emnlp-main.378](https://doi.org/10.18653/v1/2024.emnlp-main.378)
- Source ID: `src-paper-2024-right-for-right-reasons`
