# PRD 및 Wiki Agent 사양

## 제품 목표

연구 논문과 개인 자료를 지속적으로 통합하고, 사용자의 질문에 Wiki 근거를
제시하며 답변하는 clone 가능한 LLM Wiki 도구를 제공한다.

## 핵심 사용자

- Knowledge Graph와 LLM Reasoning을 공부하는 대학원 진학 예정자
- 논문을 Markdown으로 축적하고 싶은 연구자
- MCP를 통해 동일한 지식베이스를 사용하는 AI Agent

## 기능 요구사항

### Wiki

- Concept, Method, Paper 페이지
- 제목·본문·태그 검색
- 내부 링크 및 관련 페이지
- venue/year/tier 필터
- track/presentation type 표시
- 출처 및 업데이트 시각화

### Question Agent

- 질문 전에 Wiki 검색
- 상위 근거 페이지 조회
- 근거 기반 답변과 페이지 인용
- 근거 부족 명시
- OpenAI API와 local-grounded fallback

### Maintenance Agent

- Source 등록 및 중복 탐지
- 신규/수정 페이지 proposal
- reviewed 페이지 보호
- 검증 후 index/graph 갱신
- Journal 기록

### MCP Tools

- `wiki_search`
- `wiki_get_page`
- `wiki_list_pages`
- `wiki_get_related`
- `wiki_graph`
- `wiki_validate`
- `source_list`
- `source_register`
- `wiki_ask`

Paper 응답에는 `year`, `venue`, `track`, `tier`, `presentation_type`,
`official_url`이 포함된다.

## Wiki Agent 권한

| 작업 | 권한 |
|---|---|
| Wiki 검색/읽기 | 자동 허용 |
| 질문 답변 | 자동 허용, 근거 필수 |
| 신규 draft 생성 | 허용 |
| reviewed 페이지 수정 제안 | 허용 |
| reviewed 페이지 즉시 교체 | 금지 |
| Source 원본 수정/삭제 | 금지 |
| Validator 실행 | 자동 허용 |

## 비기능 요구사항

- Python 3.10 이상
- API 키 없이 Viewer와 검색 실행 가능
- 로컬 기본 바인딩 `127.0.0.1`
- Windows/macOS/Linux에서 경로 독립 실행
- Git diff로 Wiki 변경 검토 가능

## 성공 기준

1. clone 후 기본 Wiki를 바로 열 수 있다.
2. 논문 한 건을 추가하고 페이지를 재생성할 수 있다.
3. 질문 결과에 근거 페이지가 표시된다.
4. 외부 MCP 클라이언트가 Wiki를 검색할 수 있다.
5. Validator가 누락 메타데이터와 깨진 링크를 탐지한다.
