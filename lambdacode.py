import os
import boto3

bedrock = boto3.client("bedrock-runtime")

MODEL_ID = os.environ.get("MODEL_ID", "mistral.voxtral-mini-3b-2507")
SYSTEM_PROMPT = os.environ.get(
    "SYSTEM_PROMPT",
    "You are an AI assistant."
)

def lambda_handler(event, context):
    # Handle HTTP API payload
    if "body" in event and event["body"]:
        import json
        body = json.loads(event["body"])
        user_prompt = body.get("prompt")
    else:
        user_prompt = event.get("prompt")

    if not user_prompt:
        user_prompt = "Explain what an AI agent is"

    response = bedrock.converse(
        modelId=MODEL_ID,
        messages=[
            {
                "role": "system",
                "content": [{"text": SYSTEM_PROMPT}]
            },
            {
                "role": "user",
                "content": [{"text": user_prompt}]
            }
        ],
        inferenceConfig={
            "maxTokens": 200,
            "temperature": 0.4
        }
    )

    output_text = response["output"]["message"]["content"][0]["text"]

    return {
        "statusCode": 200,
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps({
            "agent": "enterprise-research-agent",
            "model": MODEL_ID,
            "input": user_prompt,
            "output": output_text.strip()
        })
    }
