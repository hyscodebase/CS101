#define _POSIX_C_SOURCE 200809L

#include <arpa/inet.h>
#include <netinet/in.h>
#include <stdio.h>
#include <string.h>
#include <sys/socket.h>
#include <unistd.h>

int main(void) {
    int server = socket(AF_INET, SOCK_DGRAM, 0);
    int client = socket(AF_INET, SOCK_DGRAM, 0);
    if (server == -1 || client == -1) {
        perror("socket");
        return 1;
    }

    struct sockaddr_in server_address = {0};
    server_address.sin_family = AF_INET;
    server_address.sin_addr.s_addr = htonl(INADDR_LOOPBACK);
    server_address.sin_port = htons(0);
    if (bind(server, (struct sockaddr *)&server_address, sizeof(server_address)) == -1) {
        perror("bind");
        return 1;
    }
    socklen_t server_length = sizeof(server_address);
    getsockname(server, (struct sockaddr *)&server_address, &server_length);

    sendto(client, "ping", 5, 0, (struct sockaddr *)&server_address, sizeof(server_address));

    char request[32] = {0};
    struct sockaddr_in client_address = {0};
    socklen_t client_length = sizeof(client_address);
    ssize_t count = recvfrom(server, request, sizeof(request) - 1, 0,
                             (struct sockaddr *)&client_address, &client_length);
    if (count <= 0) {
        perror("recvfrom server");
        return 1;
    }
    sendto(server, "pong", 5, 0, (struct sockaddr *)&client_address, client_length);

    char response[32] = {0};
    count = recvfrom(client, response, sizeof(response) - 1, 0, NULL, NULL);
    if (count <= 0) {
        perror("recvfrom client");
        return 1;
    }

    printf("UDP datagram reply from 127.0.0.1:%u: %s\n",
           (unsigned)ntohs(server_address.sin_port), response);
    close(client);
    close(server);
    return strcmp(request, "ping") == 0 && strcmp(response, "pong") == 0 ? 0 : 1;
}
