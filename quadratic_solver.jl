# Function to solve quadratic equations of the form ax^2 + bx + c = 0
function solve_quadratic(a, b, c)
    # Calculate the discriminant
    discriminant = b^2 - 4*a*c
    
    if discriminant > 0
        # Two real roots
        x1 = (-b + sqrt(discriminant)) / (2*a)
        x2 = (-b - sqrt(discriminant)) / (2*a)
        return ("Two real roots", x1, x2)
    elseif discriminant == 0
        # One real root
        x = -b / (2*a)
        return ("One real root", x, x)
    else
        # Complex roots
        real_part = -b / (2*a)
        imaginary_part = sqrt(-discriminant) / (2*a)
        return ("Complex roots", complex(real_part, imaginary_part), complex(real_part, -imaginary_part))
    end
end

# Example usage
println("Example: solving x^2 - 5x + 6 = 0")
result = solve_quadratic(1, -5, 6)
println(result)

println("\nExample: solving x^2 - 2x + 1 = 0")
result = solve_quadratic(1, -2, 1)
println(result)

println("\nExample: solving x^2 + 1 = 0")
result = solve_quadratic(1, 0, 1)
println(result)