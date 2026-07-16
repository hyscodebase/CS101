/* POSIX 파일 API를 이용한 최소 시스템 콜 경계 예제. */
#include <fcntl.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/stat.h>
#include <unistd.h>

int main(void) {
    char path[] = "/tmp/cs101-syscall-XXXXXX";
    const char message[] = "hello through a file descriptor\n";
    char buffer[64] = {0};
    int fd = mkstemp(path);

    if (fd == -1) {
        perror("mkstemp");
        return 1;
    }
    unlink(path); /* 이름은 즉시 제거하지만 열린 FD는 계속 유효하다. */
    if (write(fd, message, strlen(message)) == -1) {
        perror("write");
        close(fd);
        return 1;
    }
    if (lseek(fd, 0, SEEK_SET) == -1 || read(fd, buffer, sizeof buffer - 1) == -1) {
        perror("read/lseek");
        close(fd);
        return 1;
    }
    printf("pid=%ld fd=%d data=%s", (long)getpid(), fd, buffer);
    if (close(fd) == -1) {
        perror("close");
        return 1;
    }
    return 0;
}
