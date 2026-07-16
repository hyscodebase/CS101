#define _POSIX_C_SOURCE 200809L

#include <fcntl.h>
#include <stdio.h>
#include <string.h>
#include <unistd.h>

static int write_all(int fd, const char *data, size_t length) {
    size_t written = 0;
    while (written < length) {
        ssize_t result = write(fd, data + written, length - written);
        if (result < 0) {
            return -1;
        }
        written += (size_t)result;
    }
    return 0;
}

int main(void) {
    char path[] = "/tmp/cs101-io-XXXXXX";
    int seed_fd = mkstemp(path);
    if (seed_fd == -1) {
        perror("mkstemp");
        return 1;
    }
    close(seed_fd);

    int fd = open(path, O_RDWR | O_TRUNC, 0600);
    if (fd == -1) {
        perror("open");
        unlink(path);
        return 1;
    }

    const char first[] = "ABCDE";
    const char second[] = "xy";
    if (write_all(fd, first, strlen(first)) == -1 ||
        lseek(fd, 2, SEEK_SET) == (off_t)-1 ||
        write_all(fd, second, strlen(second)) == -1 ||
        lseek(fd, 0, SEEK_SET) == (off_t)-1) {
        perror("file operation");
        close(fd);
        unlink(path);
        return 1;
    }

    char buffer[16] = {0};
    ssize_t count = read(fd, buffer, sizeof(buffer) - 1);
    if (count < 0) {
        perror("read");
        close(fd);
        unlink(path);
        return 1;
    }
    printf("after overwriting at offset 2: %s (bytes=%zd)\n", buffer, count);

    close(fd);
    unlink(path);
    return strcmp(buffer, "ABxyE") == 0 ? 0 : 1;
}
