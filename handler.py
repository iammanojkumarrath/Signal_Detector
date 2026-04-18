import json
from utils.fetcher import fetch_page_text
from signals.expansion_detector import detect_expansion_signal

def lambda_handler(event, context):
    """
    Standard Serverless entry point.
    """
    try:
        # Parse the incoming JSON body
        body = json.loads(event.get("body", "{}"))
        company = body.get("company")
        url = body.get("url")
        
        if not company or not url:
            return {"statusCode": 400, "body": json.dumps({"error": "Missing company or url"})}

        # 1. Fetch data
        text = fetch_page_text(url)
        if not text:
            return {"statusCode": 500, "body": json.dumps({"error": "Failed to fetch page"})}
            
        # 2. Detect signal
        signal = detect_expansion_signal(text, company, url)
        
        # 3. Return response
        if signal:
            return {"statusCode": 200, "body": json.dumps(signal)}
        else:
            return {"statusCode": 200, "body": json.dumps({"message": "No expansion signal detected."})}
            
    except Exception as e:
        return {"statusCode": 500, "body": json.dumps({"error": str(e)})}