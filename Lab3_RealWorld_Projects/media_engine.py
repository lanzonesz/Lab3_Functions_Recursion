# media_engine.py

def signal_shutdown(power):
    """Recursive function for Exercise 2."""
    # Base case: if power hits 0, stop.
    if power <= 0:
        print("Final signal strength: 0")
        return 1 # Returns 1 to count the final call
    
    print(f"Current signal strength: {power}")
    # Recursive step: call itself with power - 1
    return 1 + signal_shutdown(power - 1)

def play_count_stream(limit):
    """Generator for Exercise 3."""
    for i in range(limit + 1):
        # Only yield squares of EVEN numbers
        if i % 2 == 0:
            yield i * i