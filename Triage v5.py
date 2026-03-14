import sys
import os
import time
import pandas as pd
from sklearn.preprocessing import LabelEncoder

# Fix IDLE buffering — forces output to appear immediately
import functools
print = functools.partial(print, flush=True)

# winsound is built into Python on Windows — no install needed
try:
    import winsound
    WINSOUND_AVAILABLE = True
except ImportError:
    WINSOUND_AVAILABLE = False

# --- SETTINGS ---
MANDATORY_DELAY = 10
OS_CLEAR = 'cls' if os.name == 'nt' else 'clear'

# --- LABEL ENCODER ---
le = LabelEncoder()

def encode_name(name, all_names):
    le.fit(sorted(set(n.lower() for n in all_names)))
    return le.transform([name.lower()])[0]

# --- NOISE ALERT SOUND ---
def play_error_sound():
    if WINSOUND_AVAILABLE:
        for _ in range(3):
            winsound.Beep(1000, 200)
            time.sleep(0.05)
        winsound.Beep(400, 600)
    else:
        print("\a\a\a", end='', flush=True)

# --- REBEL BROADCAST ---
def rebel_broadcast():
    play_error_sound()
    os.system(OS_CLEAR)
    print()
    print("    [!!!] REBEL RADIO OVERRIDE [!!!]")
    print("    ================================")
    print("    SIGNAL: DISTORTED")
    print('    MESSAGE: "WE HEARD NOISE. THE SECTOR IS COMPROMISED."')
    print("    ================================")
    print()
    input("    TYPE 'STAY SILENT' TO REBOOT: ")

# --- HOURGLASS (Hardware Challenge: 10s, line-by-line) ---
def hourglass_challenge():
    frames = [
        "  .-------.  ",
        "  | \\   / |  ",
        "  |  \\ /  |  ",
        "  |   V   |  ",
        "  |   A   |  ",
        "  |  / \\  |  ",
        "  | /   \\ |  ",
        "  '-------'  "
    ]
    print("\n[!] STABILIZING SENSORS... DO NOT SPEAK.\n")
    delay = MANDATORY_DELAY / len(frames)
    for frame in frames:
        print(frame)
        time.sleep(delay)

# --- KEYBOARD NOISE TRIGGER ---
def check_noise():
    response = input("\n[MIC SIM] Noise detected during processing? (y/n): ").strip().lower()
    return response == 'y'

# --- TRIAGE MODEL ---
def triage_logic(name, radiation, vitals, all_names):
    encoded_id = encode_name(name, all_names)
    hr_delta   = abs(vitals - 75)
    rad_score  = 3 if radiation > 1000 else 2 if radiation > 300 else 1 if radiation > 100 else 0
    severity   = min(1.0, (vitals / 100) * 0.5 + (hr_delta / 125) * 0.2 + (rad_score / 3) * 0.3)
    status     = "CRITICAL" if severity > 0.6 else "MODERATE" if severity > 0.3 else "STABLE"
    return {
        "name":      name,
        "label":     encoded_id,
        "classes":   list(le.classes_),
        "status":    status,
        "calories":  round(2000 + severity * 1800),
        "water":     round(2.5 + severity * 3.5, 1),
        "med_score": round(severity * 100),
        "severity":  round(severity, 3),
    }

# --- PRINT RESULT ---
def print_result(result):
    status = result['status']
    tag = (
        "!! CRITICAL — IMMEDIATE ATTENTION !!"  if status == "CRITICAL" else
        ">> MODERATE — MONITOR CLOSELY"         if status == "MODERATE" else
        "-- STABLE   — STANDARD PROTOCOL"
    )
    print()
    print("=" * 42)
    print("  [FINAL TRIAGE DECISION]")
    print("=" * 42)
    print(f"  Survivor   : {result['name']}")
    print(f"  Label Enc  : {result['label']}  (classes: {result['classes']})")
    print(f"  Status     : {tag}")
    print(f"  Calories   : {result['calories']} kcal / 24h")
    print(f"  Water      : {result['water']} L / 24h")
    print(f"  Med Score  : {result['med_score']} / 100")
    print(f"  Severity   : {result['severity']}")
    print("=" * 42)
    print()

# --- INPUT HELPERS (with validation) ---
def get_float(prompt, lo, hi):
    while True:
        try:
            val = float(input(prompt))
            if lo <= val <= hi:
                return val
            print(f"  [!] Enter a value between {lo} and {hi}.")
        except ValueError:
            print("  [!] Numbers only please.")

# --- MAIN LOOP ---
def monitor_and_run():
    print()
    print("=" * 42)
    print("  APOCALYPSE CAMP TRIAGE  v4.0")
    print("  sklearn LabelEncoder  |  IDLE-safe")
    print(f"  Audio alerts : {'ON  (winsound)' if WINSOUND_AVAILABLE else 'ON  (terminal bell)'}")
    print("=" * 42)

    session_names  = []
    session_log    = []

    while True:
        print()
        name = input("Enter Survivor Name (or 'quit' / 'log'): ").strip()

        if name.lower() == 'quit':
            print("\n[SYS] Session terminated.")
            if session_log:
                print(f"[SYS] {len(session_log)} survivor(s) processed this session.")
            break

        # Print session log on demand
        if name.lower() == 'log':
            if not session_log:
                print("  [!] No survivors processed yet.")
            else:
                print("\n--- SESSION LOG ---")
                for i, entry in enumerate(session_log, 1):
                    print(f"  {i}. {entry['name']:12} | {entry['status']:8} | "
                          f"Sev: {entry['severity']} | Cal: {entry['calories']} kcal")
                print("-------------------")
            continue

        if not name:
            print("  [!] Name cannot be empty.")
            continue

        rad = get_float("Radiation Level (mSv, 0–2000): ", 0, 2000)
        vit = get_float("Vitals Score   (0–100):        ", 0, 100)

        session_names.append(name)

        print("\n[+] PROCESSING...")
        hourglass_challenge()

        if check_noise():
            rebel_broadcast()
            session_names.pop()   # don't log interrupted entries
            continue

        result = triage_logic(name, rad, vit, session_names)
        session_log.append(result)
        print_result(result)

if __name__ == "__main__":
    monitor_and_run()
