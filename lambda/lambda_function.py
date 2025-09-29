import json, requests

def lambda_handler(event, context):
    r = requests.get('https://api.github.com')

    return {
        'statusCode': 200,
         "body": json.dumps({"ok": True, "rate_limit_url": r.headers.get("X-RateLimit-Url")})
    }