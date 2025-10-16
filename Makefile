# Makefile for C++ project

# Compiler
CXX = g++

# Compiler flags
CXXFLAGS = -Wall -Wextra -std=c++17

# Source directory
SRCDIR = src

# Build directory
BUILDDIR = build

# Test directory
TESTDIR = test

# Executable name
TARGET = main

# Source files
SOURCES = $(wildcard $(SRCDIR)/*.cpp)

# Object files
OBJECTS = $(SOURCES:$(SRCDIR)/%.cpp=$(BUILDDIR)/%.o)

# Test source files
TEST_SOURCES = $(wildcard $(TESTDIR)/*.cpp)

# Test object files
TEST_OBJECTS = $(TEST_SOURCES:$(TESTDIR)/%.cpp=$(BUILDDIR)/test_%.o)

# Default target
.PHONY: all
all: build

# Build target
.PHONY: build
build: $(TARGET)

$(TARGET): $(OBJECTS)
	$(CXX) $(CXXFLAGS) -o $@ $^

$(BUILDDIR)/%.o: $(SRCDIR)/%.cpp
	@mkdir -p $(BUILDDIR)
	$(CXX) $(CXXFLAGS) -c $< -o $@

# Test target
.PHONY: test
test: build_tests run_tests

.PHONY: build_tests
build_tests: $(OBJECTS) $(TEST_OBJECTS)
	@echo "Building tests..."
	$(CXX) $(CXXFLAGS) -o test_runner $(OBJECTS) $(TEST_OBJECTS)

$(BUILDDIR)/test_%.o: $(TESTDIR)/%.cpp
	@mkdir -p $(BUILDDIR)
	$(CXX) $(CXXFLAGS) -c $< -o $@

.PHONY: run_tests
run_tests:
	@echo "Running tests..."
	./test_runner

# Clean target
.PHONY: clean
clean:
	rm -rf $(BUILDDIR)
	rm -f $(TARGET)
	rm -f test_runner
	@echo "Clean complete."

# Help target
.PHONY: help
help:
	@echo "Available targets:"
	@echo "  build - Compile the project"
	@echo "  test  - Build and run tests"
	@echo "  clean - Remove build artifacts and executables"
	@echo "  help  - Show this help message"