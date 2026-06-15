# Knowledge-Enhanced LLM Reasoning Wiki

Knowledge Graph, Knowledge-based Learning, LLM Reasoning 연구를 지속적으로
정리하고 질문할 수 있는 **MCP 기반 LLM Wiki**다. 2022년부터 2026년 6월 14일
현재 공개된 ICLR, ICML, KDD, NeurIPS, AAAI, CIKM, EMNLP, ACL, EACL,
The Web Conference(WWW) 문헌을 선별해 기본 지식베이스로 제공한다.

![MVP 화면](demo/MVP_SCREENSHOT.png)

## 무엇을 만들었는가

- Markdown Wiki: 사람이 읽고 Git diff로 검토할 수 있는 지식 원본
- Source Registry: 출처 URL, checksum, version, 갱신 상태 관리
- Wiki Repository: 검색, 필터, 내부 링크, 관계 그래프, validator
- Wiki Agent: 질문 전에 Wiki를 검색하고 답변과 근거 페이지를 함께 반환
- MCP Server: 외부 AI Agent가 동일한 Wiki 도구를 호출하는 stdio 서버
- Web Viewer: 왼쪽 탐색, 가운데 문서/그래프, 오른쪽 질문 Agent의 독립 스크롤 3단 UI
- Harness: Contract, Procedure, Journal, Preference 기반 운영 규칙

API 키가 없어도 검색과 `local-grounded` 질문 답변이 동작한다. 생성형 종합 답변이
필요할 때만 OpenAI Responses API를 선택적으로 사용한다.

## 5분 실행

필수 환경은 Python 3.10 이상뿐이다.

```bash
cd KnowledgeReasoningWiki
python3 scripts/build_wiki.py
./run.sh
```

브라우저에서 [http://127.0.0.1:8765](http://127.0.0.1:8765)를 연다.
`run.sh`는 가상환경이 있으면 자동으로 사용한다.

왼쪽 논문 목록, 가운데 Wiki 문서, 오른쪽 Agent 대화는 각각 독립적으로
스크롤된다. 개념 페이지는 한 줄 정의뿐 아니라 상세 설명, 핵심 구성 요소,
동작 과정, LLM 연구와의 연결, 연구 쟁점, 한계까지 제공한다.
논문 페이지는 연구 동기, 해결하려는 문제, 제안 방법, 단계별 동작 과정,
핵심 기여, 한계 순서로 읽을 수 있다. Survey와 평가 논문은 새 알고리즘처럼
표현하지 않고 각각 문헌 분류 절차와 평가 설계를 방법으로 설명한다.

직접 실행할 수도 있다.

```bash
python3 run.py --port 8765
```

## 전체 기능 설치

MCP와 OpenAI 질문 Agent까지 사용하려면 다음과 같이 설치한다.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[all]"
cp .env.example .env
```

`.env`는 자동 로드하지 않으므로 실행 셸에 필요한 값을 설정한다.

```bash
export OPENAI_API_KEY="..."
export OPENAI_MODEL="gpt-5-mini"
./run.sh
```

키가 있으면 Agent는 OpenAI Responses API로 Wiki evidence를 종합한다. 키가
없거나 `openai` 패키지가 없으면 자동으로 `local-grounded` 모드로 돌아간다.

## 처음 보는 사용자가 자기 논문 한 건 추가하기

논문 페이지를 직접 작성할 필요는 없다. 다음 명령은 catalog 추가, Wiki 재생성,
validator 실행을 한 번에 수행한다.

```bash
python3 scripts/add_paper.py \
  --title "Example Paper" \
  --year 2025 \
  --venue ACL \
  --track "Main Long Paper" \
  --presentation-type not-specified \
  --url "https://example.org/paper" \
  --topics "knowledge-graph,llm-reasoning" \
  --summary "이 논문의 한 줄 요약" \
  --contribution "핵심 방법과 기여" \
  --limitations "확인된 한계"
```

지원 venue는 `ICLR`, `ICML`, `KDD`, `NeurIPS`, `AAAI`, `CIKM`, `EMNLP`,
`ACL`, `EACL`, `WWW`다. 범위 분류는 `--tier core|adjacent|background`로
정한다. 공식 발표 유형을 확인했다면 `--presentation-type`에 `poster`,
`spotlight`, `highlight`, `oral` 중 하나를 넣고 근거 URL을
`--presentation-source-url`로 기록한다.

개인 Markdown/PDF 같은 원본을 Source Registry에 등록하려면:

```bash
PYTHONPATH=src python3 -m krwiki.cli --root . source-add \
  "My research note" "local://raw/my-note.md" --local-path raw/my-note.md
```

같은 URI의 로컬 파일 내용이 달라지면 checksum을 비교해 `version`이 증가하고
기존 checksum은 `versions` 이력에 남는다. `raw/` 원본은 도구가 수정하지 않는다.

## 질문 Agent는 왜 API가 선택 사항인가

MCP와 LLM은 역할이 다르다.

1. MCP Server는 검색, 페이지 읽기, 관계 조회, 검증 같은 **도구 인터페이스**다.
2. Wiki Agent는 질문을 검색어로 바꾸고 근거를 선택하는 **작업 절차**다.
3. GPT 같은 모델은 선택된 근거를 비교·종합해 자연어 답변을 만드는 **생성기**다.

과제 데모가 API 키에 의존하면 재현성이 낮아진다. 따라서 기본 모드는 검색된
Wiki 문장을 조합하고 페이지 ID를 인용한다. `OPENAI_API_KEY`를 설정하면 같은
retrieval 결과를 Responses API에 전달해 더 자연스러운 종합 답변을 만든다.
두 모드 모두 Wiki에 없는 제목, 학회, 연도, 수치를 만들지 않는 Contract를 따른다.

## MCP Server

설치 후 stdio 서버를 실행한다.

```bash
krwiki-mcp
```

소스 트리에서 직접 실행:

```bash
PYTHONPATH=src python3 -m krwiki.mcp_server
```

일반적인 MCP client 설정 예시는 다음과 같다. `<REPO>`를 clone한 절대경로로
바꾼다.

```json
{
  "mcpServers": {
    "knowledge-reasoning-wiki": {
      "command": "<REPO>/.venv/bin/python",
      "args": ["-m", "krwiki.mcp_server"],
      "cwd": "<REPO>"
    }
  }
}
```

제공 도구:

| Tool | 역할 |
|---|---|
| `wiki_search` | 제목, 태그, 본문, venue/year/tier/track/presentation 검색 |
| `wiki_get_page` | 안정적인 page ID로 본문 읽기 |
| `wiki_list_pages` | type, venue, year, tier 필터 |
| `wiki_get_related` | 연결된 Wiki 페이지 조회 |
| `wiki_graph` | 시각화용 node/edge 반환 |
| `wiki_validate` | schema, URL, 내부 링크 검증 |
| `wiki_ask` | Wiki 근거 기반 질문 답변 |
| `source_list` | 등록 출처와 version 조회 |
| `source_register` | URL/checksum 기반 출처 등록·갱신 |

## 구조

```text
KnowledgeReasoningWiki/
├── AGENTS.md, RULES.md
├── harness/
│   ├── CONTRACT.md
│   ├── PROCEDURE.md
│   ├── JOURNAL.md
│   └── PREFERENCE.md
├── data/
│   ├── papers.json
│   ├── concepts.json
│   ├── sources/registry.json
│   └── proposals/
├── raw/
├── wiki/
│   ├── index.md
│   ├── concepts/
│   └── papers/<VENUE>/<YEAR>/
├── src/krwiki/
│   ├── repository.py
│   ├── agent.py
│   ├── source_registry.py
│   ├── server.py
│   └── mcp_server.py
├── app/static/
├── scripts/
├── hooks/
├── tests/
└── docs/
```

`data/papers.json`과 `data/concepts.json`은 구조화된 입력이고, `scripts/build_wiki.py`
가 Wiki Markdown과 coverage 문서를 결정적으로 생성한다. 사용자가 등록한 출처는
재빌드해도 보존된다.

## Harness Engineering

### Contract

시스템이 지켜야 할 불변조건이다. 모든 paper에는 연도, venue, track, 범위 tier,
presentation type, 출처가 있고, 모든 답변에는 근거 page ID가 포함된다. 근거가
없으면 추측하지 않는다.

### Procedure

`등록 → 중복 검사 → 기존 Wiki 검색 → proposal → 검증 → 적용 → index/graph 갱신
→ Journal 기록` 순서를 정의한다. 질문은 `검색 → 근거 조회 → 답변 → 인용` 순서다.

### Journal

도메인 선택, 저장 형식, API fallback, source 정책 같은 결정과 구현 라운드를
기록한다. Agent가 왜 현재 구조를 택했는지 복원할 수 있다.

### Preference

공식 proceedings 우선, 영어 논문 제목 유지, 한국어 설명, 검증된 소규모 컬렉션
우선, 어두운 3단 UI 같은 사용자 선호를 저장한다.

## Source Update 정책

Source와 Wiki는 동일하지 않다. Source는 원본 증거이고 Wiki는 유지보수 가능한
해석이다.

1. URL과 가능하면 로컬 checksum을 등록한다.
2. 같은 URI의 checksum이 같으면 `unchanged`로 표시한다.
3. checksum이 바뀌면 version을 올리고 이전 checksum을 보존한다.
4. 변경 내용을 `data/proposals/`에서 검토한다.
5. reviewed Wiki를 자동 덮어쓰지 않는다.
6. 승인된 변경만 재빌드하고 Journal에 기록한다.

현재 MVP는 등록, 중복 탐지, version 이력, validator를 구현한다. 원격 URL의
본문 자동 수집과 semantic diff 적용은 다음 확장 범위이며, 무단 수집이나 PDF
재배포를 피하기 위해 기본값에서 제외했다.

## 문헌 컬렉션

기본 catalog에는 **67편**이 들어 있다.

- 연도: 2022 10편, 2023 9편, 2024 18편, 2025 19편, 2026 공개 11편
- venue: ICLR 7, ICML 2, KDD 2, NeurIPS 5, AAAI 6, CIKM 2, EMNLP 11,
  ACL 7, EACL 3, WWW 22
- 범위: core 46, adjacent 14, background 7
- 공식 발표 유형: poster 6, spotlight 1, not-specified 60

이 숫자는 각 학회의 전체 proceedings가 아니라 도메인에 맞게 선별한 수다.
2026년은 2026년 6월 14일 현재 공식 proceedings/DOI 페이지가 공개된 문헌만
포함한다. 상세 matrix는 `docs/COLLECTION_COVERAGE.md`에 생성된다.

발표 유형은 모든 학회가 동일하게 공개하는 메타데이터가 아니다. 이 Wiki는
OpenReview 등 공식 공개 페이지에서 확인한 경우에만 `poster`, `spotlight`,
`highlight`, `oral`을 기록한다. 확인할 수 없으면 acceptance를 근거로 추정하지
않고 `not-specified`로 둔다. `Main Research`, `Findings`, `Companion`,
`Demo` 같은 출판 구분은 `track`으로 별도 저장한다.

저작권이 있는 논문 PDF는 저장소에 포함하지 않고 공식 publication URL과 작성한
요약만 저장한다.

## 검증

```bash
python3 scripts/build_wiki.py
python3 hooks/validate_wiki.py
python3 -m unittest discover -s tests -v
python3 -m compileall -q src scripts hooks
```

HTTP API 확인:

```bash
curl http://127.0.0.1:8765/api/status
curl "http://127.0.0.1:8765/api/search?q=knowledge+graph"
curl -X POST http://127.0.0.1:8765/api/ask \
  -H "Content-Type: application/json" \
  -d '{"question":"GraphRAG와 일반 RAG의 차이는?"}'
```

## 과제 산출물

- `docs/01_DOMAIN_DEFINITION.md`: 지식 도메인 정의
- `docs/02_DECISION_JOURNAL.md`: Agent 의사결정 라운드와 구현 과정
- `docs/03_PRD_AND_AGENT_SPEC.md`: PRD, Wiki Agent 권한, MCP 기능
- `README.md`: 실행, 구조, 사용, 검증 가이드
- `demo/MVP_SCREENSHOT.png`: 실제 로컬 지식베이스 렌더링 화면

`submission/KnowledgeReasoningWiki_submission.zip`에는 위 Markdown 4종과 PNG 1종만
별도로 패키징한다.
