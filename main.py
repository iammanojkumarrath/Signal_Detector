import json
import os
from utils.fetcher import fetch_page_text
from signals.expansion_detector import detect_expansion_signal

def main():
    input_file = "data/inputs.json"
    output_file = "data/outputs.json"

    # 1. Load the target companies and URLs
    if not os.path.exists(input_file):
        print(f"Error: Could not find {input_file}")
        return

    with open(input_file, "r") as f:
        targets = json.load(f)

    detected_signals = []

    print(f"Starting Signal Detection Pipeline for {len(targets)} targets...\n")

    # 2. Loop through each target
    for target in targets:
        company = target.get("company")
        url = target.get("url")
        
        print(f"[*] Processing {company} ({url})...")
        
        # Step A: Fetch Data
        text = fetch_page_text(url)
        
        if text:
            print(f"    [DEBUG] Text snippet: {text[:200]}...") # <-- ADD THIS LINE
            # Step B: Analyze for Signals
            signal = detect_expansion_signal(text, company, url)
            
            if signal:
                print(f"    --> [SIGNAL FOUND] Score: {signal['signal_score']}")
                detected_signals.append(signal)
            else:
                print("    --> [NO SIGNAL] Threshold not met.")
        else:
            print("    --> [ERROR] Failed to fetch or read page.")
            
    # 3. Save all detected signals to our output file
    with open(output_file, "w") as f:
        json.dump(detected_signals, f, indent=2)

    print(f"\nPipeline Complete! {len(detected_signals)} signal(s) saved to {output_file}.")

if __name__ == "__main__":
    main()