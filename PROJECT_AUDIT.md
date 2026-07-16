# 프로젝트 감사 및 우선순위

마지막 갱신: 2026-07-16

## 원본 감사 기준선

- PDF: 129개
- 총 페이지: 2,123쪽
- 추출 문자: 246,560자
- 텍스트가 완전히 비어 있는 페이지: 0쪽
- 구성: 컴퓨터 구조 25개, 운영체제 28개, 네트워크 34개, 시스템 프로그래밍 20개, 데이터베이스 17개, 기술면접 5개
- 일부 2쪽짜리 실습 PDF는 외부 영상 안내 중심이므로 파일명과 인접 이론 자료를 함께 사용해 재현 가능한 로컬 실습으로 대체한다.

## 우선순위 백로그

| 우선순위 | 작업 | 완료 근거 |
|---|---|---|
| P0 | 지속 가능한 `/goal` 설정 | `.codex/config.toml`, `AGENTS.md`, `GOAL.md` |
| P0 | 원본 129개 전수 인덱싱 | `tmp/pdfs/catalog.tsv`에서 129/129 추출 성공(로컬 임시 산출물) |
| P0 | 5개 파트별 실습과 교재 작성 | 5개 파트 + 면접 부록, 전자책 7장 완료 |
| P0 | 실행 가능한 전체 평가기 | 전체 평가 22 PASS, 0 WARN, 0 FAIL |
| P1 | 면접 TOP 50 말하기 워크북과 퀴즈 | JSON 50문항, 반복 퀴즈, 채점표 완료 |
| P1 | 12주 학습 경로와 최종 프로젝트 | `book/00-learning-guide.md` 완료 |
| P1 | 원본 주제 커버리지 누락 검사 | PDF ID 006~129 + 면접 1~50 전부 매핑 |
| P1 | 비공개 GitHub 게시 | `hyscodebase/CS101`, `main` 브랜치 게시 완료 |
| P2 | 선택 도구(Docker, MySQL, MongoDB, Redis, Wireshark) 확장 가이드 | 핵심 코스 완료 후 보강 |
| P2 | 학습자가 제출할 빈칸형 과제/자동 채점 확대 | 핵심 코스 완료 후 보강 |

## 평가 계약

빠른 평가:

```bash
python3 scripts/evaluate_project.py
```

전체 평가:

```bash
python3 scripts/evaluate_project.py --full --json-out evaluation/latest.json
```

전체 평가는 구조, 링크, Python 문법/대표 실행, C 빌드, SQL 실행, 로컬 네트워크 안전 규칙, 원본 커버리지 수를 검사한다.

## 2026-07-16 전체 평가 결과

- 구조/인벤토리/원본/링크/문법/빌드/안전: 모두 PASS
- Part 1 Python: 20/20 실행 PASS
- Part 2 Python: 27/27 실행 PASS
- Part 3 Python: 28/28 실행 PASS
- C: 21개 경고 활성화 빌드 PASS, Part 4 전체 실행 PASS
- SQL/NoSQL 모형: 8개 실행 PASS
- 면접 퀴즈: 50문항 무결성 및 smoke test PASS
- 최종 합계: 22 PASS, 0 WARN, 0 FAIL

## 게시 경계

원본 PDF는 상업 강의 자료일 가능성이 있어 GitHub에는 게시하지 않는다. 추출 텍스트와 렌더링 이미지도 `tmp/` 아래에서만 사용한다. GitHub에는 독창적으로 작성한 교재, 코드, 평가기와 운영 문서만 올린다. 기본 공개 범위는 비공개 저장소이며, 공개 전환은 별도의 저작권·민감정보 검토 뒤에 한다.
