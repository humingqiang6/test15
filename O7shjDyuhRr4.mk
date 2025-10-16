# Makefile for compilation and cleanup

# Compiler settings
CC = gcc
CFLAGS = -Wall -Wextra -std=c99
TARGET = program
SOURCES = $(wildcard *.c)
OBJECTS = $(SOURCES:.c=.o)

# Default target
all: $(TARGET)

# Compilation target
$(TARGET): $(OBJECTS)
	$(CC) $(OBJECTS) -o $(TARGET)

# Object file compilation
%.o: %.c
	$(CC) $(CFLAGS) -c $< -o $@

# Cleanup target
clean:
	rm -f $(OBJECTS) $(TARGET)

# Phony targets
.PHONY: all clean

# Additional useful targets
install: $(TARGET)
	@echo "Installing $(TARGET)..."
	@cp $(TARGET) /usr/local/bin/
	@echo "Installation complete."

uninstall:
	@echo "Uninstalling $(TARGET)..."
	@rm -f /usr/local/bin/$(TARGET)
	@echo "Uninstallation complete."

# Help target
help:
	@echo "Available targets:"
	@echo "  all      - Build the program (default)"
	@echo "  clean    - Remove object files and executable"
	@echo "  install  - Install the program to /usr/local/bin"
	@echo "  uninstall - Uninstall the program"
	@echo "  help     - Show this help message"