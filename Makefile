# Makefile for a C++ project

# Compiler
CXX = g++

# Compiler flags
CXXFLAGS = -Wall -Wextra -std=c++17

# Source files
SOURCES = main.cpp

# Object files
OBJECTS = $(SOURCES:.cpp=.o)

# Executable name
TARGET = my_program

# Test executable name
TEST_TARGET = test_$(TARGET)

# Default target
all: $(TARGET)

# Build the main executable
$(TARGET): $(OBJECTS)
	$(CXX) $(OBJECTS) -o $(TARGET)

# Compile source files into object files
%.o: %.cpp
	$(CXX) $(CXXFLAGS) -c $< -o $@

# Build the test executable (example using a hypothetical test framework)
test_build: $(SOURCES)
	$(CXX) $(CXXFLAGS) -DTESTING_ENABLED $^ -o $(TEST_TARGET)

# Run tests (this is a placeholder, customize based on your test framework)
test: test_build
	@echo "Running tests..."
	./$(TEST_TARGET)
	@echo "Tests finished."

# Clean object files and executables
clean:
	rm -f $(OBJECTS) $(TARGET) $(TEST_TARGET)

# Declare phony targets
.PHONY: all test_build test clean