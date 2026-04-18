import json
import os
from utils.fetcher import fetch_page_text
from signals.expansion_detector import detect_expansion_signal

def run_interactive():
    print("\n" + "="*40)
    print("🚀 LIVE SIGNAL DETECTOR")
    print("="*40)
    
    # 1. Ask the user for input
    company = input("\nEnter Company Name: ")
    url = input("Enter Target URL: ")
    
    if not company or not url:
        print("Error: Both Company Name and URL are required.")
        return

    print(f"\n[*] Booting headless browser and scanning {url}...")
    
    # 2. Fetch and Analyze
    text = fetch_page_text(url)
    
    if not text:
        print("\n❌ [ERROR] Failed to fetch data from the provided URL.")
        return

    signal = detect_expansion_signal(text, company, url)
    
    # 3. Display and Save the Output
    if signal:
        print("\n✅ [SIGNAL DETECTED]")
        print("-" * 40)
        print(json.dumps(signal, indent=2))
        print("-" * 40)
        
        # --- NEW FILE SAVING LOGIC ---
        output_file = "data/outputs.json"
        existing_signals = []
        
        # Check if the file exists and has data inside
        if os.path.exists(output_file):
            try:
                with open(output_file, "r") as f:
                    existing_signals = json.load(f)
            except json.JSONDecodeError:
                # If the file exists but is empty, start with an empty list
                existing_signals = []
                
        # Append the new signal to the existing list
        existing_signals.append(signal)
        
        # Write the updated list back to the JSON file
        with open(output_file, "w") as f:
            json.dump(existing_signals, f, indent=2)
            
        print(f"\n💾 Success! Signal appended and saved to {output_file}")
        # -----------------------------
        
    else:
        print("\n⚠️ [NO SIGNAL] Target did not meet the keyword threshold.")

if __name__ == "__main__":
    run_interactive()