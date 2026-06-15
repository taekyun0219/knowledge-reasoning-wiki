# Agent 의사결정 과정 및 Journal

## 목표

처음 보는 사용자가 저장소를 clone하고 자신의 자료 하나를 넣은 뒤 30분 안에
Wiki 페이지를 만들고, 검색·질문·시각화할 수 있어야 한다.

## 주요 결정

### Markdown 중심 저장소

SQLite만 사용하면 사람이 직접 검토하거나 Git으로 변경 이력을 확인하기 어렵다.
따라서 Markdown을 지식의 기준 저장소로 사용하고, 실행 시 메모리 인덱스를 만든다.

### 질문 Agent와 MCP 분리

MCP는 Wiki 검색과 수정 도구를 제공하지만 답변을 생성하는 LLM은 아니다.
GUI의 Question Agent는 선택적으로 OpenAI Responses API를 사용한다. API 키가
없을 때도 검색 결과를 조합하는 local-grounded 모드로 동작한다.

### Source와 Wiki 분리

원본 자료는 `raw/`와 Source Registry에 보존한다. Wiki는 Source를 해석한
유지보수 문서다. Source가 변경되면 기존 Wiki를 즉시 덮어쓰지 않고 proposal과
diff를 생성하도록 설계했다.

### Wiki Agent 역할

Wiki Agent는 단순 채팅 UI가 아니다. 질문 라우팅, 근거 검색, 페이지 연결,
업데이트 제안, 검증 결과 표시를 담당한다. Source 삭제와 reviewed 페이지의
무승인 교체는 허용하지 않는다.

## 하네스 엔지니어링

- Contract: 시스템의 약속과 불변조건
- Procedure: 수집, 질문, 업데이트 순서
- Journal: 결정과 작업 이력
- Preference: 도메인, 출처, 문체, UI 선호

세부 내용은 `harness/`의 네 문서에 유지한다.

## 구현 라운드

1. 과제 요구사항과 강의자료 분석
2. 지식 도메인 및 분류 기준 확정
3. 공식 출판정보 기반 논문 후보 수집
4. Markdown 스키마와 Source Registry 설계
5. Repository와 검색 구현
6. Question Agent와 optional OpenAI provider 구현
7. MCP 도구 구현
8. 3-pane UI와 관계 그래프 구현
9. Validator, 테스트, MVP 캡처

## 범위 확장 라운드

1. 수집 시작 연도를 2023년에서 2022년으로 확장
2. The Web Conference(WWW)를 대상 학회에 추가
3. 2022년 기반 연구와 2022~2026 WWW 후보를 공식 DOI/출판 페이지로 확인
4. 67편으로 catalog 확장
5. `track`, `presentation_type`, `presentation_source_url` 메타데이터 도입
6. OpenReview에서 공식 확인된 ICLR poster/spotlight만 세부 등급으로 기록
7. 공개 근거가 없는 발표 형식은 `not-specified`로 유지
