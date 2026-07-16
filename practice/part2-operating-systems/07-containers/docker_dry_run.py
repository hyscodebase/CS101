"""Docker와 Swarm 학습 명령을 실행하지 않고 생명주기 순서로 출력한다."""

from __future__ import annotations


def main() -> None:
    commands = [
        ("build", "docker build --tag cs101-os-lab:local 07-containers"),
        (
            "run-minimal",
            "docker run --rm --read-only --cap-drop ALL --network none "
            "--memory 128m --cpus 0.5 cs101-os-lab:local",
        ),
        ("inspect", "docker image inspect cs101-os-lab:local"),
        ("swarm-init", "docker swarm init"),
        ("service", "docker service create --name cs101-lab --replicas 3 cs101-os-lab:local"),
        ("scale", "docker service scale cs101-lab=5"),
        ("cleanup-service", "docker service rm cs101-lab"),
        ("cleanup-swarm", "docker swarm leave --force"),
    ]
    print("DRY RUN ONLY - Docker was not contacted; no image/service/swarm was changed")
    for number, (stage, command) in enumerate(commands, 1):
        risk = " [changes Docker state]" if stage not in {"inspect"} else " [read-only]"
        print(f"{number}. {stage:16} {command}{risk}")
    print("\nSwarm steps require explicit approval and a disposable lab host; they are not auto-run.")


if __name__ == "__main__":
    main()
