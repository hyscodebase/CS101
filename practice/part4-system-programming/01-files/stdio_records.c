#include <stdio.h>
#include <string.h>

struct Record {
    int id;
    char name[16];
};

int main(void) {
    FILE *text = tmpfile();
    if (text == NULL) {
        perror("tmpfile text");
        return 1;
    }
    fprintf(text, "%d %s\n", 7, "Ada");
    rewind(text);

    int id = 0;
    char name[16] = {0};
    if (fscanf(text, "%d %15s", &id, name) != 2) {
        fputs("could not parse text record\n", stderr);
        fclose(text);
        return 1;
    }
    printf("text record: id=%d name=%s position=%ld\n", id, name, ftell(text));
    fclose(text);

    FILE *binary = tmpfile();
    if (binary == NULL) {
        perror("tmpfile binary");
        return 1;
    }
    const struct Record source = {42, "Grace"};
    if (fwrite(&source, sizeof(source), 1, binary) != 1) {
        perror("fwrite");
        fclose(binary);
        return 1;
    }
    rewind(binary);
    struct Record loaded = {0, ""};
    if (fread(&loaded, sizeof(loaded), 1, binary) != 1) {
        perror("fread");
        fclose(binary);
        return 1;
    }
    printf("binary record: id=%d name=%s bytes=%zu\n", loaded.id, loaded.name, sizeof(loaded));
    fclose(binary);
    return 0;
}
