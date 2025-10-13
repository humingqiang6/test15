#!/usr/bin/env python3
"""
Script to generate a random-named .jl file containing Julia code for matrix creation and transposition.
"""

import uuid

def generate_julia_code():
    """Generates the Julia code string."""
    code = """# Julia code to create a matrix, transpose it, and print the result
A = [1 2; 3 4]
println("Original Matrix A:")
display(A)
A_transpose = A'
println("\\nTransposed Matrix A':")
display(A_transpose)
"""
    return code

def main():
    """Main function to create the random-named .jl file."""
    # Generate a random UUID and create the filename
    random_filename = f"matrix_ops_{str(uuid.uuid4())[:8]}.jl"
    julia_code_content = generate_julia_code()

    with open(random_filename, 'w') as f:
        f.write(julia_code_content)

    print(f"Created Julia file: {random_filename}")

if __name__ == "__main__":
    main()