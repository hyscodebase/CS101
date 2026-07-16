#define _POSIX_C_SOURCE 200809L

#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>

int main(void) {
    char path[] = "/tmp/cs101-fd-XXXXXX";
    int fd = mkstemp(path);
    if (fd == -1) {
        perror("mkstemp");
        return 1;
    }

    const char message[] = "file descriptor and stream\n";
    if (write(fd, message, sizeof(message) - 1) != (ssize_t)(sizeof(message) - 1)) {
        perror("write");
        close(fd);
        unlink(path);
        return 1;
    }

    /* fdopen wraps the existing descriptor. fclose will close it too. */
    FILE *stream = fdopen(fd, "r+");
    if (stream == NULL) {
        perror("fdopen");
        close(fd);
        unlink(path);
        return 1;
    }

    rewind(stream);
    char buffer[128];
    if (fgets(buffer, sizeof(buffer), stream) == NULL) {
        perror("fgets");
        fclose(stream);
        unlink(path);
        return 1;
    }

    printf("low-level fd=%d, stream's fd=%d\n", fd, fileno(stream));
    printf("read through FILE*: %s", buffer);

    if (fclose(stream) == EOF) {
        perror("fclose");
        unlink(path);
        return 1;
    }
    unlink(path);
    return 0;
}
