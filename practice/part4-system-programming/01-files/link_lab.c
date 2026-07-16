#define _POSIX_C_SOURCE 200809L

#include <fcntl.h>
#include <inttypes.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/stat.h>
#include <unistd.h>

int main(void) {
    char directory[] = "/tmp/cs101-link-XXXXXX";
    if (mkdtemp(directory) == NULL) {
        perror("mkdtemp");
        return 1;
    }

    char original[256], hard[256], symbolic[256];
    snprintf(original, sizeof(original), "%s/original.txt", directory);
    snprintf(hard, sizeof(hard), "%s/hard.txt", directory);
    snprintf(symbolic, sizeof(symbolic), "%s/symbolic.txt", directory);

    int fd = open(original, O_CREAT | O_WRONLY, 0600);
    if (fd == -1 || write(fd, "data\n", 5) != 5) {
        perror("create original");
        if (fd != -1) close(fd);
        rmdir(directory);
        return 1;
    }
    close(fd);

    if (link(original, hard) == -1 || symlink("original.txt", symbolic) == -1) {
        perror("link");
        unlink(original);
        unlink(hard);
        unlink(symbolic);
        rmdir(directory);
        return 1;
    }

    struct stat original_stat, hard_stat, symbolic_stat;
    if (stat(original, &original_stat) == -1 || stat(hard, &hard_stat) == -1 ||
        lstat(symbolic, &symbolic_stat) == -1) {
        perror("stat");
        return 1;
    }
    printf("original inode=%ju, hard inode=%ju, link count=%ju\n",
           (uintmax_t)original_stat.st_ino,
           (uintmax_t)hard_stat.st_ino,
           (uintmax_t)original_stat.st_nlink);
    printf("symbolic entry is symlink: %s\n", S_ISLNK(symbolic_stat.st_mode) ? "yes" : "no");

    unlink(original);
    printf("after deleting original: hard=%s symbolic-target=%s\n",
           access(hard, F_OK) == 0 ? "alive" : "missing",
           access(symbolic, F_OK) == 0 ? "alive" : "missing");

    unlink(hard);
    unlink(symbolic);
    rmdir(directory);
    return 0;
}
