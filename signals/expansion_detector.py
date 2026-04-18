import datetime

# 1. Define our scoring dictionary
# We give higher points to specific phrases, and lower points to general words.
KEYWORD_WEIGHTS = {
    # Existing words...
    "pan-india": 40,
    "hindi": 20,
    
    # NEW: Global / Remote Expansion words
    "remote - india": 40,
    "apac region": 30,
    "distributed team": 20,
    "global expansion": 30,
    "india (remote)": 40,
    "bengaluru": 20,
    "hyderabad": 20
}
def detect_expansion_signal(text, company, url):
    """
    Analyzes text for regional or multilingual hiring expansion.
    Returns a structured dictionary if a signal is detected, otherwise None.
    """
    if not text:
        return None

    score = 0
    matched_keywords = []
    
    # 2. Loop through our dictionary and check if the word is in the text
    for keyword, weight in KEYWORD_WEIGHTS.items():
        if keyword in text: # text is already lowercase from our fetcher
            score += weight
            matched_keywords.append(keyword)
            
    # 3. Check if the score meets our threshold
    if score >= 60:
        return {
            "company": company,
            "signal_type": "regional_multilingual_expansion",
            "source_url": url,
            "matched_keywords": matched_keywords,
            "signal_score": min(score, 100), # Cap the score at 100
            "detected_at": datetime.datetime.now().isoformat(),
            "reason": f"Detected expansion/language hiring intent based on keywords."
        }
        
    return None

# --- Quick Test ---
if __name__ == "__main__":
    # A fake piece of text to test our logic
    sample_text = "we are doing mass hiring for our new office. we need bilingual engineers fluent in hindi and tamil."
    
    result = detect_expansion_signal(sample_text, "TestCorp", "http://test.com")
    
    import json
    print(json.dumps(result, indent=2))