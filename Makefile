# Variables
CXX = g++
CXXFLAGS = -Wall -Wextra -std=c++17
SRCDIR = src
OBJDIR = obj
BINDIR = bin
SOURCES = $(wildcard $(SRCDIR)/*.cpp)
OBJECTS = $(SOURCES:$(SRCDIR)/%.cpp=$(OBJDIR)/%.o)
TARGET = $(BINDIR)/my_program

# Default target
all: build

# Build target
build: $(TARGET)

$(TARGET): $(OBJECTS)
	@mkdir -p $(BINDIR)
	$(CXX) $(OBJECTS) -o $@
	@echo "Linking complete!"

$(OBJDIR)/%.o: $(SRCDIR)/%.cpp
	@mkdir -p $(OBJDIR)
	$(CXX) $(CXXFLAGS) -c $< -o $@
	@echo "Compiled $<"

# Test target (example, customize as needed)
test: build
	@echo "Running tests..."
	# Add your test commands here, e.g., ./$(TARGET) --test
	@echo "Tests completed."

# Clean target
clean:
	@echo "Cleaning build artifacts..."
	$(RM) -r $(OBJDIR) $(BINDIR)
	@echo "Clean complete!"

.PHONY: all build test clean