CC ?= cc
CPPFLAGS ?= -D_DARWIN_C_SOURCE
CFLAGS ?= -std=c11 -Wall -Wextra -Wpedantic -O0 -g -pthread

SOURCES := $(wildcard 01-files/*.c 02-processes-threads/*.c 03-sockets/*.c)
PROGRAMS := $(patsubst %.c,build/%,$(SOURCES))

.PHONY: all run clean

all: $(PROGRAMS)

build/%: %.c
	@mkdir -p $(dir $@)
	$(CC) $(CPPFLAGS) $(CFLAGS) $< -o $@

run: all
	@set -e; for program in $(PROGRAMS); do \
		printf '\n>>> %s\n' "$$program"; \
		"$$program"; \
	done

clean:
	rm -rf build
