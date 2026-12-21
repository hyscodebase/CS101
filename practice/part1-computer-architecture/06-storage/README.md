# 06. 보조기억장치와 RAID

[컴퓨터 구조 실습 목록](../README.md) · [전자책](../../../book/01-computer-architecture.md)

## 개념

HDD는 회전하는 플래터의 트랙·섹터를 헤드가 읽으며, 접근 시간은 주로 탐색·회전 지연·전송 시간으로 나뉩니다. 플래시는 셀에 비트를 저장하고, 페이지 단위로 읽고 쓰며 더 큰 블록 단위로 지웁니다. SLC에서 QLC로 갈수록 셀당 비트와 용량 효율은 늘지만 일반적으로 수명·성능·신뢰성의 절충이 생깁니다.

RAID는 여러 드라이브를 하나의 논리 장치처럼 묶습니다. 스트라이핑은 처리량, 미러링과 패리티는 내고장성을 얻지만 RAID는 백업과 같지 않습니다. 디스크 스케줄러는 요청 순서를 바꾸어 헤드 이동을 줄일 수 있으나, 효율·공정성·최악 대기 시간 사이의 절충이 있습니다.

## 학습 목표

- HDD와 플래시의 물리적 특성이 접근 비용에 미치는 영향을 설명한다.
- RAID 0/1/4/5/6의 최소 드라이브·가용 용량·내고장성을 비교한다.
- XOR 패리티로 한 조각을 복구한다.
- 여섯 디스크 스케줄링 정책의 순서와 총 헤드 이동을 계산한다.

## 실행법

```bash
python3 practice/part1-computer-architecture/06-storage/storage_latency.py
python3 practice/part1-computer-architecture/06-storage/raid_lab.py
python3 practice/part1-computer-architecture/06-storage/disk_scheduling.py
python3 practice/part1-computer-architecture/06-storage/disk_scheduling.py --head 50 --requests 95 180 34 119 11 123 62 64
```

## 관찰 포인트

- 작은 임의 읽기는 HDD에서 전송 시간보다 탐색·회전 지연의 비중이 큽니다.
- SSTF는 평균 이동을 줄이지만 멀리 있는 요청이 계속 밀릴 수 있습니다.
- SCAN은 실제 디스크 끝까지 가고, LOOK은 마지막 요청까지만 갑니다.
- RAID 5는 패리티 위치를 분산해 RAID 4의 전용 패리티 병목을 줄입니다.
- 패리티로 한 드라이브 손실을 복구할 수 있어도 삭제·랜섬웨어·화재를 막지는 못합니다.

## 변형 과제

1. RPM과 전송률을 바꾸어 어느 지연 요소가 지배적인지 찾으세요.
2. SSTF에 시간과 함께 도착하는 요청을 추가해 기아를 재현하세요.
3. RAID 5의 각 스트라이프마다 패리티 디스크를 회전시키는 표를 출력하세요.
4. C-LOOK의 점프 거리를 헤드 이동 비용에 포함/제외했을 때 비교하세요.

## 자가점검

- [ ] 트랙·섹터·실린더·블록의 차이를 설명할 수 있다.
- [ ] 플래시에서 덮어쓰기가 복잡한 이유를 삭제 단위와 연결해 말할 수 있다.
- [ ] RAID 1의 가용 용량과 RAID 5의 가용 용량을 계산할 수 있다.
- [ ] 가장 적은 헤드 이동 정책이 항상 가장 공정하지는 않음을 설명할 수 있다.
- [ ] “RAID는 백업이 아니다”의 이유를 말할 수 있다.

---

[← 메모리와 캐시](../05-memory-cache/README.md) · [GPU →](../07-parallel-gpu/README.md)
