#define _POSIX_C_SOURCE 200809L

#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/socket.h>
#include <sys/wait.h>
#include <unistd.h>

int main(void) {
    int sockets[2];
    if (socketpair(AF_UNIX, SOCK_STREAM, 0, sockets) == -1) {
        perror("socketpair");
        return 1;
    }

    pid_t child = fork();
    if (child == -1) {
        perror("fork");
        return 1;
    }
    if (child == 0) {
        close(sockets[0]);
        char buffer[32] = {0};
        if (recv(sockets[1], buffer, sizeof(buffer) - 1, 0) <= 0) _exit(1);
        const char reply[] = "pong";
        send(sockets[1], reply, sizeof(reply), 0);
        close(sockets[1]);
        _exit(strcmp(buffer, "ping") == 0 ? 0 : 1);
    }

    close(sockets[1]);
    send(sockets[0], "ping", 5, 0);
    char reply[32] = {0};
    recv(sockets[0], reply, sizeof(reply) - 1, 0);
    close(sockets[0]);

    int status = 0;
    waitpid(child, &status, 0);
    printf("parent received over local socketpair: %s\n", reply);
    return strcmp(reply, "pong") == 0 && WIFEXITED(status) && WEXITSTATUS(status) == 0 ? 0 : 1;
}
