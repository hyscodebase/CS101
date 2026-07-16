#define _POSIX_C_SOURCE 200809L

#include <dirent.h>
#include <fcntl.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/stat.h>
#include <unistd.h>

int main(void) {
    char directory[] = "/tmp/cs101-dir-XXXXXX";
    if (mkdtemp(directory) == NULL) {
        perror("mkdtemp");
        return 1;
    }

    char file_path[256];
    char child_path[256];
    snprintf(file_path, sizeof(file_path), "%s/note.txt", directory);
    snprintf(child_path, sizeof(child_path), "%s/child", directory);

    int fd = open(file_path, O_CREAT | O_WRONLY, 0600);
    if (fd == -1 || mkdir(child_path, 0700) == -1) {
        perror("create entries");
        if (fd != -1) close(fd);
        unlink(file_path);
        rmdir(child_path);
        rmdir(directory);
        return 1;
    }
    close(fd);

    DIR *stream = opendir(directory);
    if (stream == NULL) {
        perror("opendir");
        unlink(file_path);
        rmdir(child_path);
        rmdir(directory);
        return 1;
    }

    puts("directory entries:");
    struct dirent *entry;
    while ((entry = readdir(stream)) != NULL) {
        if (strcmp(entry->d_name, ".") != 0 && strcmp(entry->d_name, "..") != 0) {
            printf("- %s\n", entry->d_name);
        }
    }
    closedir(stream);

    unlink(file_path);
    rmdir(child_path);
    rmdir(directory);
    return 0;
}
