# Makefile for a C++ project

# Compiler
CXX = g++

# Compiler flags
CXXFLAGS = -Wall -Wextra -std=c++17

# Source files
SOURCES = main.cpp src/utils.cpp

# Object files
OBJECTS = $(SOURCES:.cpp=.o)

# Executable name
TARGET = myapp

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

# Build the test executable
test_build: $(OBJECTS)
	$(CXX) $(CXXFLAGS) -DUNIT_TEST $(OBJECTS) -o $(TEST_TARGET)

# Run tests (this is a placeholder, adapt to your test framework)
test: test_build
	./$(TEST_TARGET)

# Clean object files and executables
clean:
	rm -f $(OBJECTS) $(TARGET) $(TEST_TARGET)

# Declare phony targets
.PHONY: all test_build test clean