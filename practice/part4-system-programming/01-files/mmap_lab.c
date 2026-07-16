#define _POSIX_C_SOURCE 200809L

#include <fcntl.h>
#include <stdio.h>
#include <string.h>
#include <sys/mman.h>
#include <unistd.h>

int main(void) {
    char path[] = "/tmp/cs101-mmap-XXXXXX";
    int fd = mkstemp(path);
    if (fd == -1) {
        perror("mkstemp");
        return 1;
    }

    long page_size = sysconf(_SC_PAGESIZE);
    if (page_size <= 0 || ftruncate(fd, (off_t)page_size) == -1) {
        perror("prepare mapping");
        close(fd);
        unlink(path);
        return 1;
    }

    char *mapping = mmap(NULL, (size_t)page_size, PROT_READ | PROT_WRITE, MAP_SHARED, fd, 0);
    if (mapping == MAP_FAILED) {
        perror("mmap");
        close(fd);
        unlink(path);
        return 1;
    }
    memcpy(mapping, "changed through memory", 23);
    if (msync(mapping, (size_t)page_size, MS_SYNC) == -1 ||
        munmap(mapping, (size_t)page_size) == -1 ||
        lseek(fd, 0, SEEK_SET) == (off_t)-1) {
        perror("mapping operation");
        close(fd);
        unlink(path);
        return 1;
    }

    char buffer[64] = {0};
    if (read(fd, buffer, sizeof(buffer) - 1) < 0) {
        perror("read");
        close(fd);
        unlink(path);
        return 1;
    }
    printf("page size=%ld, file begins with: %s\n", page_size, buffer);

    close(fd);
    unlink(path);
    return 0;
}
