"""
Recursive Algorithms: Factorial and Fibonacci
Design and implementation with proper algorithm design and recursion
"""

def factorial(n):
    """
    Calculate factorial of n using recursion.
    
    Algorithm:
    - n! = n × (n-1)! with base case: 0! = 1
    
    Args:
        n (int): Non-negative integer
        
    Returns:
        int: Factorial of n
        
    Raises:
        ValueError: If n is negative
        TypeError: If n is not an integer
    """
    # Input validation
    if not isinstance(n, int):
        raise TypeError(f"Input must be an integer, got {type(n).__name__}")
    
    if n < 0:
        raise ValueError(f"Factorial is not defined for negative numbers. Got {n}")
    
    # Base case
    if n == 0 or n == 1:
        return 1
    
    # Recursive case
    return n * factorial(n - 1)


def fibonacci(n):
    """
    Calculate the nth Fibonacci number using recursion.
    
    Algorithm:
    - F(n) = F(n-1) + F(n-2)
    - Base cases: F(0) = 0, F(1) = 1
    
    Args:
        n (int): Non-negative integer (position in Fibonacci sequence)
        
    Returns:
        int: The nth Fibonacci number
        
    Raises:
        ValueError: If n is negative
        TypeError: If n is not an integer
    """
    # Input validation
    if not isinstance(n, int):
        raise TypeError(f"Input must be an integer, got {type(n).__name__}")
    
    if n < 0:
        raise ValueError(f"Fibonacci index must be non-negative. Got {n}")
    
    # Base cases
    if n == 0:
        return 0
    if n == 1:
        return 1
    
    # Recursive case
    return fibonacci(n - 1) + fibonacci(n - 2)


def fibonacci_optimized(n, memo=None):
    """
    Calculate the nth Fibonacci number using memoization (dynamic programming).
    Much more efficient for larger values.
    
    Args:
        n (int): Non-negative integer
        memo (dict): Memoization cache (used internally)
        
    Returns:
        int: The nth Fibonacci number
    """
    if not isinstance(n, int):
        raise TypeError(f"Input must be an integer, got {type(n).__name__}")
    
    if n < 0:
        raise ValueError(f"Fibonacci index must be non-negative. Got {n}")
    
    if memo is None:
        memo = {}
    
    # Check if already calculated
    if n in memo:
        return memo[n]
    
    # Base cases
    if n == 0:
        return 0
    if n == 1:
        return 1
    
    # Recursive case with memoization
    memo[n] = fibonacci_optimized(n - 1, memo) + fibonacci_optimized(n - 2, memo)
    return memo[n]


def main():
    """Main program to demonstrate factorial and Fibonacci calculations."""
    
    print("=" * 60)
    print("RECURSIVE ALGORITHMS: FACTORIAL AND FIBONACCI")
    print("=" * 60)
    
    while True:
        print("\nMenu:")
        print("1. Calculate Factorial")
        print("2. Calculate Fibonacci")
        print("3. Exit")
        
        choice = input("\nEnter your choice (1-3): ").strip()
        
        if choice == '1':
            print("\n--- FACTORIAL CALCULATION ---")
            try:
                num = int(input("Enter a non-negative integer: "))
                result = factorial(num)
                print(f"\n{num}! = {result}")
            except ValueError as e:
                print(f"Error: {e}")
            except TypeError as e:
                print(f"Error: {e}")
            except RecursionError:
                print("Error: Recursion limit exceeded. Number is too large.")
        
        elif choice == '2':
            print("\n--- FIBONACCI CALCULATION ---")
            try:
                num = int(input("Enter a non-negative integer: "))
                
                # Use optimized version for better performance
                result = fibonacci_optimized(num)
                print(f"\nF({num}) = {result}")
                
                # Show first few Fibonacci numbers for context
                if num <= 10:
                    print("\nFibonacci sequence up to F({}):")
                    sequence = [fibonacci_optimized(i) for i in range(num + 1)]
                    print(sequence)
                    
            except ValueError as e:
                print(f"Error: {e}")
            except TypeError as e:
                print(f"Error: {e}")
        
        elif choice == '3':
            print("\nThank you for using the Recursive Algorithms program!")
            break
        
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()