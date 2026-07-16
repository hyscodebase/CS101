"""읽기 전용 이미지 계층과 컨테이너 writable layer의 CoW 성질 모형."""

from __future__ import annotations

import hashlib
import json


def merge(layers: list[dict[str, str]]) -> dict[str, str]:
    result: dict[str, str] = {}
    for layer in layers:
        result.update(layer)
    return result


def digest(layer: dict[str, str]) -> str:
    canonical = json.dumps(layer, sort_keys=True, separators=(",", ":")).encode()
    return "sha256:" + hashlib.sha256(canonical).hexdigest()[:16]


def main() -> None:
    base = {"/etc/os-release": "Tiny Linux", "/bin/python": "runtime-v1"}
    dependencies = {"/app/requirements.lock": "none"}
    application = {"/app/main.py": "print('hello')"}
    image_layers = [base, dependencies, application]

    print("image layers:")
    for number, layer in enumerate(image_layers):
        print(f" layer-{number} {digest(layer)} files={sorted(layer)}")
    image_view = merge(image_layers)
    image_digest = digest(image_view)
    print(f"merged image {image_digest}: {image_view}")

    writable = {"/app/output.log": "container-only", "/app/main.py": "print('changed at runtime')"}
    container_view = merge([*image_layers, writable])
    print(f"container view: {container_view}")
    print(f"image unchanged: {merge(image_layers) == image_view}, digest={digest(merge(image_layers))}")


if __name__ == "__main__":
    main()
