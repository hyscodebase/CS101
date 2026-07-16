#define _POSIX_C_SOURCE 200809L

#include <arpa/inet.h>
#include <netinet/in.h>
#include <pthread.h>
#include <stdio.h>
#include <string.h>
#include <sys/socket.h>
#include <unistd.h>

struct Server {
    int listening_fd;
    int ok;
};

static void *serve_once(void *argument) {
    struct Server *server = argument;
    int connection = accept(server->listening_fd, NULL, NULL);
    if (connection == -1) {
        perror("accept");
        return NULL;
    }
    char request[32] = {0};
    ssize_t count = recv(connection, request, sizeof(request) - 1, 0);
    if (count > 0 && strcmp(request, "ping") == 0) {
        const char response[] = "pong";
        server->ok = send(connection, response, sizeof(response), 0) == (ssize_t)sizeof(response);
    }
    close(connection);
    return NULL;
}

int main(void) {
    int listening = socket(AF_INET, SOCK_STREAM, 0);
    if (listening == -1) {
        perror("socket");
        return 1;
    }

    struct sockaddr_in address = {0};
    address.sin_family = AF_INET;
    address.sin_addr.s_addr = htonl(INADDR_LOOPBACK);
    address.sin_port = htons(0); /* Let the OS choose an unused port. */
    if (bind(listening, (struct sockaddr *)&address, sizeof(address)) == -1 ||
        listen(listening, 1) == -1) {
        perror("bind/listen");
        close(listening);
        return 1;
    }
    socklen_t address_length = sizeof(address);
    if (getsockname(listening, (struct sockaddr *)&address, &address_length) == -1) {
        perror("getsockname");
        close(listening);
        return 1;
    }

    struct Server server = {listening, 0};
    pthread_t thread;
    if (pthread_create(&thread, NULL, serve_once, &server) != 0) {
        fputs("pthread_create failed\n", stderr);
        close(listening);
        return 1;
    }

    int client = socket(AF_INET, SOCK_STREAM, 0);
    if (client == -1 || connect(client, (struct sockaddr *)&address, sizeof(address)) == -1) {
        perror("client socket/connect");
        close(listening);
        return 1;
    }
    send(client, "ping", 5, 0);
    char response[32] = {0};
    recv(client, response, sizeof(response) - 1, 0);
    close(client);

    pthread_join(thread, NULL);
    close(listening);
    printf("127.0.0.1:%u replied: %s\n", (unsigned)ntohs(address.sin_port), response);
    return server.ok && strcmp(response, "pong") == 0 ? 0 : 1;
}
