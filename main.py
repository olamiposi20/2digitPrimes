def is_prime(n):
    """
    Check if a number is prime
    """
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    
    # Check divisibility from 3 to square root of n
    for i in range(3, int(n**0.5) + 1, 2):
        if n % i == 0:
            return False
    return True

def find_two_digit_primes():
    """
    Find all prime numbers with exactly 2 digits
    """
    two_digit_primes = []
    
    # Two-digit numbers range from 10 to 99
    for num in range(10, 100):
        if is_prime(num):
            two_digit_primes.append(num)
    
    return two_digit_primes

# Main program
if __name__ == "__main__":
    primes = find_two_digit_primes()
    
    print("All 2-digit prime numbers:")
    print(primes)
    
    print(f"\nTotal count: {len(primes)}")
    
    # Print in a formatted way
    print("\nFormatted output:")
    for i, prime in enumerate(primes, 1):
        print(f"{prime:2d}", end=" ")
        if i % 10 == 0:
            print()