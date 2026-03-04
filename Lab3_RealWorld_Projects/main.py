# main.py
import access_control as ac
import media_engine as me

SEED_NUM = 5 
FAVORITE_ARTIST = "THE MARIAS"
CONTROL_NUM = max(1, SEED_NUM) 

def main():
    # EXERCISE 1: Secure Access
    print("--- EXERCISE 1 ---")
    my_level = ac.compute_access_level(CONTROL_NUM, FAVORITE_ARTIST)
    my_threshold = CONTROL_NUM * 5
    result = ac.validate_access(my_level, my_threshold)
    print(f"Result: {result}\n")

    # EXERCISE 2: Signal Shutdown
    print("--- EXERCISE 2 ---")
    # Initial power = CONTROL_NUM + length of artist
    initial_power = CONTROL_NUM + len(FAVORITE_ARTIST)
    calls = me.signal_shutdown(initial_power)
    print(f"Total Recursive Calls: {calls}\n")

    # EXERCISE 3: Media Analytics
    print("--- EXERCISE 3 ---")
    print("Processing Started") # Decorator manual log
    limit = CONTROL_NUM + len(FAVORITE_ARTIST)
    total_plays = 0
    records = 0
    
    for val in me.play_count_stream(limit):
        print(f"Record found: {val}")
        total_plays += val
        records += 1
    
    print("Processing Completed")
    print(f"Total Plays: {total_plays}")
    print(f"Records Processed: {records}")

if __name__ == "__main__":
    main()