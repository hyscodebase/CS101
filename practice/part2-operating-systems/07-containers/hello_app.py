"""컨테이너 이미지에 넣을 외부 의존성 없는 예시 앱."""

import os


print(f"hello from pid={os.getpid()}; mode={os.environ.get('APP_MODE', 'study')}")
