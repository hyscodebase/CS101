# 07. 컨테이너

[운영체제 실습 목록](../README.md) · [전자책](../../../book/02-operating-systems.md)

## 개념

컨테이너는 애플리케이션이 보는 프로세스, 파일 시스템, 네트워크 등의 범위를 격리하고 자원 사용을 제한하는 운영체제 수준 가상화입니다. 일반적으로 같은 호스트 커널을 공유한다는 점이 각자 게스트 커널을 가진 VM과 다릅니다. 격리는 보안의 중요한 층이지만 자동으로 완전한 경계가 되는 것은 아니므로 권한과 이미지 출처를 함께 관리해야 합니다.

이미지는 읽기 전용 계층의 묶음이고, 컨테이너 실행 시 그 위에 쓰기 가능한 계층이 추가됩니다. 컨테이너 안의 변경은 기본 이미지 자체를 바꾸지 않습니다. 레지스트리는 이미지를 저장·배포하며, 오케스트레이터는 여러 컨테이너의 배치, 확장, 네트워킹, 장애 복구를 자동화합니다.

## 학습 목표

- VM과 컨테이너의 커널 경계를 구분한다.
- namespace 관점의 "서로 다른 보기"와 자원 제한을 설명한다.
- 이미지 계층, digest, 실행 컨테이너의 writable layer를 이해한다.
- Docker 명령의 build/run/scale/cleanup 생명주기를 dry-run으로 읽는다.

## 실행법

```bash
python3 practice/part2-operating-systems/07-containers/container_model.py
python3 practice/part2-operating-systems/07-containers/image_layers.py
python3 practice/part2-operating-systems/07-containers/docker_dry_run.py
```

Docker가 설치되어 있지 않아도 세 예제 모두 실행됩니다. `docker_dry_run.py`는 Docker 데몬에 접속하지 않고 명령 문자열만 출력합니다. 출력 예시의 `07-containers`는 `practice/part2-operating-systems/`를 기준으로 한 상대 경로입니다.

실제 빌드 과정은 [`Dockerfile`](Dockerfile)에서 확인하세요. 이미지에 복사할 [예제 앱](hello_app.py)과 빌드에서 [제외할 파일](.dockerignore)을 비교해 보세요. 위 명령은 이미지를 빌드하거나 내려받지 않습니다.

## 관찰 포인트

- 두 컨테이너 모형은 같은 호스트 커널 문자열을 공유하지만 서로 다른 PID 보기와 파일 보기를 가집니다.
- 이미지 digest는 계층 내용이 바뀌면 달라집니다. 태그보다 내용 식별에 적합한 이유입니다.
- 실행 컨테이너의 쓰기 계층을 바꿔도 이미지의 병합 결과는 그대로입니다.
- 최소 권한 실행 예의 `--read-only`, `--cap-drop ALL`, `--network none`이 각각 줄이는 권한을 생각하세요.
- Swarm/Kubernetes 같은 오케스트레이션은 컨테이너 "하나를 실행"하는 문제보다 서비스의 원하는 상태를 계속 맞추는 문제를 다룹니다.

## 변형 과제

1. 컨테이너 B에서만 보이는 환경 변수를 추가하고 A와 비교하세요.
2. 이미지 계층에 삭제 표시(whiteout)를 추가해 이전 파일을 가리는 기능을 구현하세요.
3. 이미지의 한 글자를 바꾸고 SHA-256 digest가 얼마나 달라지는지 비교하세요.
4. dry-run에 health check와 CPU/메모리 제한 옵션을 추가하세요.

## 자가 점검

- [ ] 컨테이너가 VM보다 대개 가벼운 이유를 커널 관점에서 말할 수 있다.
- [ ] 이미지와 실행 컨테이너의 차이를 설명할 수 있다.
- [ ] 레지스트리와 오케스트레이터의 역할을 구분할 수 있다.
- [ ] 컨테이너 격리와 최소 권한을 함께 적용해야 하는 이유를 말할 수 있다.

---

[← 파일 시스템](../06-file-systems/README.md) · [네트워크 실습 →](../../part3-network/README.md)
