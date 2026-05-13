import time
import threading

# --- Setup ---
password = "Ntita"
easy_mode, meduim_mode, hard_mode = "x", "y", "z"
high_score = 0

# --- Login ---
user_pass = input("Enter your password: ")
if user_pass == password:
    print("Access Granted🔓👍")
    print("Welcome to RED🔴 & GREEN🟢 LIGHT!")
    time.sleep(2)
    
    mode = input("Which mode do wanna play on? (x/y/z): ")
    
    # Set difficulty based on mode
    if mode == "x":
        target = 10
        timer_limit = 20
    elif mode == "y":
        target = 20
        timer_limit = 15
    else:
        target = 30
        timer_limit = 10

    print(f"\n--- HOW TO PLAY ---")
    print(f"Goal: Type 'a' and press Enter as many times as possible!")
    print(f"Target: {target} points | Time: {timer_limit}s")
    print(f"High Score: {high_score} (Top Left)")
    
    time.sleep(3)
    print("\nLoading...")
    time.sleep(1)
    
    # Countdown
    for i in range(5, 0, -1):
        print(f"{i}...")
        time.sleep(1)
    print("🟢 GREEN LIGHT! START TAPPING 'a'!")

    # --- Game Logic ---
    score = 0
    start_time = time.time()
    
    while True:
        elapsed = time.time() - start_time
        remaining = timer_limit - elapsed
        
        if remaining <= 0:
            print("\n🔴 RED LIGHT! STOP!")
            break
            
        # Last 5 seconds warning
        if remaining <= 5:
            print(f"⚠️  {int(remaining)}s LEFT! (ORANGE)")
        
        user_tap = input(f"[{high_score}] Taps: {score} | Time: {int(remaining)}s >> ")
        if user_tap.lower() == "a":
            score += 1

    # --- Results ---
    print(f"\nFINAL SCORE: {score}")
    if score >= target:
        print("WINNER! 🎉 You survived the game.")
        if score > high_score:
            high_score = score
    else:
        print("ELIMINATED! 💀 You didn't tap fast enough.")

else:
    print("Wrong password🔒")
    input("Did you forgot your password?")

