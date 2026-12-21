# 05. 가상 메모리와 캐시

[운영체제 실습 목록](../README.md) · [전자책](../../../book/02-operating-systems.md)

## 개념

가상 메모리는 각 프로세스에 독립된 연속 주소 공간처럼 보이는 추상화를 주고, 운영체제와 하드웨어가 이를 실제 물리 메모리 프레임에 매핑합니다. 가상 주소를 페이지 번호와 오프셋으로 나눈 뒤 페이지 테이블에서 프레임 번호를 찾아 물리 주소를 만듭니다. TLB는 최근 주소 변환을 기억하는 작은 캐시입니다.

요구 페이징은 페이지를 실제로 필요할 때 적재합니다. 메모리에 없는 페이지에 접근하면 페이지 폴트가 발생하고, 빈 프레임이 없으면 교체 정책이 희생 페이지를 고릅니다. 교체가 지나치게 빈번해 실제 작업보다 이동에 시간을 더 쓰는 상태가 스래싱입니다.

Copy-on-write(CoW)는 `fork` 직후 물리 페이지를 읽기 전용으로 공유하고, 어느 쪽이 쓸 때 해당 페이지만 복제합니다. 캐시의 쓰기 정책은 원본과 복사본의 일관성 및 성능 사이를 조절합니다.

## 학습 목표

- 주소를 페이지 번호/오프셋으로 나누고 페이지 테이블로 변환한다.
- 유효·보호·참조·수정 비트의 용도를 설명한다.
- 요구 페이징, 페이지 폴트, 스래싱의 인과 관계를 설명한다.
- FIFO, 2차 기회, LRU, OPT 교체 결과를 비교한다.
- CoW와 write-through/write-back의 지연 복사·지연 반영을 구분한다.

## 실행법

```bash
python3 practice/part2-operating-systems/05-virtual-memory/address_translation.py
python3 practice/part2-operating-systems/05-virtual-memory/demand_paging.py
python3 practice/part2-operating-systems/05-virtual-memory/page_replacement.py
python3 practice/part2-operating-systems/05-virtual-memory/page_replacement.py --frames 4 --references 1,2,3,4,1,2,5,1,2,3,4,5
python3 practice/part2-operating-systems/05-virtual-memory/page_fault_observer.py
python3 practice/part2-operating-systems/05-virtual-memory/cow_model.py
python3 practice/part2-operating-systems/05-virtual-memory/cache_policies.py
```

## 관찰 포인트

- 페이지 크기가 256바이트면 하위 8비트가 오프셋입니다. 페이지를 옮겨도 오프셋은 변하지 않습니다.
- 참조열의 지역성과 프레임 수가 폴트 횟수를 크게 바꿉니다.
- OPT는 미래를 알아야 하므로 실사용 정책이라기보다 다른 알고리즘의 이론적 기준입니다.
- `page_fault_observer.py`의 값은 OS가 제공하는 프로세스 누적 통계의 변화량입니다. Python 할당자·미리 적재·플랫폼 차이 때문에 정확히 페이지 수와 일치하지 않을 수 있습니다.
- CoW 모형에서 fork 자체는 페이지를 복제하지 않고 참조 수만 늘립니다. 쓰는 순간 물리 페이지 ID가 갈라집니다.
- write-back은 빠를 수 있지만 dirty 데이터를 축출/flush할 때 원본 저장소에 반영해야 합니다.

## 변형 과제

1. 페이지 크기를 128, 512로 바꾸고 같은 가상 주소의 분해 결과를 비교하세요.
2. 프레임 수를 2–6으로 바꾸며 각 교체 알고리즘의 폴트 표를 만드세요.
3. 반복되는 작은 작업 집합과 큰 순차 스캔을 섞어 스래싱 경계를 찾아보세요.
4. CoW 자식이 두 페이지 모두 쓴 뒤 참조 수를 검증하세요.
5. 캐시 주소를 `0, 2, 4, 0`처럼 바꾸어 직접 매핑 충돌을 만드세요.

## 자가 점검

- [ ] 페이지와 프레임의 차이를 설명할 수 있다.
- [ ] TLB miss와 page fault가 서로 다른 사건임을 설명할 수 있다.
- [ ] 수정 비트가 교체 비용 판단에 왜 필요한지 말할 수 있다.
- [ ] 스래싱을 단순히 "메모리가 느림"이라고 부르면 부족한 이유를 말할 수 있다.
- [ ] 시간 지역성과 공간 지역성의 예를 각각 들 수 있다.

---

[← 동기화](../04-synchronization/README.md) · [파일 시스템 →](../06-file-systems/README.md)
