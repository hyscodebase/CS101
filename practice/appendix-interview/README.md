# 부록. 기술면접 TOP 50 말하기 실습

[코스 지도](../../README.md) · [면접 워크북](../../book/06-interview-workbook.md) · [채점 기록지](score-sheet.md)

면접 답안을 통째로 외우지 않습니다. 먼저 질문만 보고 60초 동안 답한 뒤, 핵심 단서로 빠진 연결을 확인합니다. 같은 개념의 실제 코드를 가리킬 수 있으면 암기보다 훨씬 강한 답이 됩니다.

## 실행

[퀴즈 프로그램](quiz.py)은 저장소 루트에서 실행합니다. 첫 명령은 답변 후 Enter를 누르면 핵심 단서를 보여 줍니다.

```bash
python3 practice/appendix-interview/quiz.py --count 5 --reveal
python3 practice/appendix-interview/quiz.py --category network --count 10
python3 practice/appendix-interview/quiz.py --count 3 --seed 42 --reveal --non-interactive
python3 practice/appendix-interview/quiz.py --list-categories
```

## 60초 답변 구조

1. 정의: `X는 ...이다`를 한 문장으로 말합니다.
2. 동작/이유: 핵심 단계나 존재 이유를 두세 문장으로 설명합니다.
3. 비교/트레이드오프: 자주 혼동하는 개념과 무엇이 다른지 말합니다.
4. 예: 이 저장소에서 실행한 실습이나 실제 사례를 하나 연결합니다.

## 자가 채점(각 0–2점, 총 10점)

| 항목 | 0점 | 1점 | 2점 |
|---|---|---|---|
| 정확성 | 핵심 오류 | 일부 모호 | 정확한 정의와 관계 |
| 구조 | 나열/중단 | 순서는 있으나 장황 | 정의-원리-예가 선명 |
| 원리 | 용어만 언급 | 일부 이유 설명 | 원인과 결과 연결 |
| 트레이드오프 | 없음 | 한쪽만 설명 | 조건에 따른 선택 설명 |
| 경험 연결 | 없음 | 일반 예시 | 직접 실행한 코드/관찰 |

7점 미만이면 답안을 더 길게 외우지 말고 해당 파트의 연결 실습을 다시 실행하세요. 점수와 다음 보완 행동은 [score-sheet.md](score-sheet.md)에 기록합니다.

## 범위

- 1–20: 컴퓨터 구조, 운영체제, 시스템 프로그래밍
- 21–40: 네트워크와 HTTP
- 41–50: 데이터베이스

질문은 [`questions.json`](questions.json)에 있으며, 원본 5개 면접 PDF의 50개 주제를 모두 포함합니다. 단서는 모범답안 전문이 아니라 스스로 답을 복구하기 위한 핵심어입니다.
