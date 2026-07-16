#define _POSIX_C_SOURCE 200809L

#include <fcntl.h>
#include <inttypes.h>
#include <stdio.h>
#include <sys/stat.h>
#include <unistd.h>

static void print_metadata(const char *label, const struct stat *metadata) {
    printf("%s: type=%s size=%jd mode=%03o links=%ju inode=%ju\n",
           label,
           S_ISREG(metadata->st_mode) ? "regular" : "other",
           (intmax_t)metadata->st_size,
           (unsigned)(metadata->st_mode & 0777),
           (uintmax_t)metadata->st_nlink,
           (uintmax_t)metadata->st_ino);
}

int main(void) {
    char path[] = "/tmp/cs101-stat-XXXXXX";
    int fd = mkstemp(path);
    if (fd == -1) {
        perror("mkstemp");
        return 1;
    }
    if (write(fd, "metadata", 8) != 8 || fchmod(fd, 0640) == -1) {
        perror("prepare file");
        close(fd);
        unlink(path);
        return 1;
    }

    struct stat by_fd, by_path;
    if (fstat(fd, &by_fd) == -1 || stat(path, &by_path) == -1) {
        perror("stat");
        close(fd);
        unlink(path);
        return 1;
    }
    print_metadata("fstat", &by_fd);
    print_metadata("stat ", &by_path);

    close(fd);
    unlink(path);
    return 0;
}
