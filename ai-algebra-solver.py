import sympy as sp

def solve_equation(equation_str):
    """
    Solves an algebraic equation for the variable (assumes 'x' as default variable).
    
    Args:
        equation_str (str): The equation as a string, e.g., "2*x + 3 = 7"
    
    Returns:
        dict: Solution details including steps and result.
    """
    try:
        # Parse the equation
        left, right = equation_str.split('=')
        eq = sp.Eq(sp.sympify(left.strip()), sp.sympify(right.strip()))
        
        # Solve for x
        x = sp.symbols('x')
        solution = sp.solve(eq, x)
        
        # Generate step-by-step explanation
        steps = [
            f"Original equation: {eq}",
            f"Subtract {right.strip()} from both sides: {left.strip()} - {right.strip()} = 0",
            f"Solved for x: x = {solution[0]}" if solution else "No solution"
        ]
        
        return {
            "solution": solution[0] if solution else None,
            "steps": "\n".join(steps)
        }
    except Exception as e:
        return {"error": str(e)}

# Example usage
if __name__ == "__main__":
    eq = input("Enter an equation (e.g., 2*x + 3 = 7): ")
    result = solve_equation(eq)
    if "error" in result:
        print(f"Error: {result['error']}")
    else:
        print(result["steps"])
        print(f"Final solution: x = {result['solution']}")