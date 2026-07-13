import os
import requests
import json
from dotenv import load_dotenv

# Load local environment variables from .env if present
load_dotenv()

# Configuration
GATEWAY_URL = os.environ.get("GATEWAY_URL", "http://localhost:8000")
LITELLM_MASTER_KEY = os.environ.get("LITELLM_MASTER_KEY")

if not LITELLM_MASTER_KEY:
    print("ERROR: LITELLM_MASTER_KEY is not set in environment or .env file.")
    exit(1)


def test_health():
    """Verify LiteLLM health endpoint."""
    print("\n--- Testing Health Endpoint ---")
    try:
        response = requests.get(f"{GATEWAY_URL}/health/readiness")
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.text}")
    except Exception as e:
        print(f"Error testing health endpoint: {e}")

def test_authentication_failure():
    """Verify that requests without or with invalid keys are rejected."""
    print("\n--- Testing Authentication Failure (Expect 401/403) ---")
    headers = {
        "Content-Type": "application/json",
        "Authorization": "Bearer invalid-key"
    }
    payload = {
        "model": "legal-core-model",
        "messages": [{"role": "user", "content": "Hello"}]
    }
    try:
        response = requests.post(f"{GATEWAY_URL}/v1/chat/completions", headers=headers, json=payload)
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.text}")
        if response.status_code in [401, 403]:
            print("SUCCESS: Request successfully unauthorized!")
        else:
            print("WARNING: Request was not unauthorized as expected.")
    except Exception as e:
        print(f"Error: {e}")

def test_chat_completions():
    """Test routing chat completions to legal-core-model."""
    print("\n--- Testing Chat Completions (legal-core-model) ---")
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {LITELLM_MASTER_KEY}"
    }
    payload = {
        "model": "legal-core-model",
        "messages": [
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": "Explain briefly what a proxy server does."}
        ],
        "temperature": 0.7
    }
    try:
        response = requests.post(f"{GATEWAY_URL}/v1/chat/completions", headers=headers, json=payload)
        print(f"Status Code: {response.status_code}")
        if response.status_code == 200:
            print("SUCCESS: Chat completion request succeeded!")
            print(json.dumps(response.json(), indent=2))
        else:
            print(f"FAILED: Status {response.status_code}")
            print(response.text)
    except Exception as e:
        print(f"Error connecting to proxy: {e}")

def test_embeddings():
    """Test generating embeddings using legal-embedding-model."""
    print("\n--- Testing Embeddings (legal-embedding-model) ---")
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {LITELLM_MASTER_KEY}"
    }
    payload = {
        "model": "legal-embedding-model",
        "input": ["Legal proxy routing service."]
    }
    try:
        response = requests.post(f"{GATEWAY_URL}/v1/embeddings", headers=headers, json=payload)
        print(f"Status Code: {response.status_code}")
        if response.status_code == 200:
            print("SUCCESS: Embedding generation succeeded!")
            res_data = response.json()
            # print only snippet of vectors to avoid clutter
            res_data['data'][0]['embedding'] = res_data['data'][0]['embedding'][:5] + ["..."]
            print(json.dumps(res_data, indent=2))
        else:
            print(f"FAILED: Status {response.status_code}")
            print(response.text)
    except Exception as e:
        print(f"Error connecting to proxy: {e}")

def test_metrics():
    """Check if Prometheus metrics endpoint is active and working."""
    print("\n--- Testing Prometheus Metrics (/metrics) ---")
    try:
        response = requests.get(f"{GATEWAY_URL}/metrics")
        print(f"Status Code: {response.status_code}")
        if response.status_code == 200:
            print("SUCCESS: Metrics endpoint is active!")
            # Print first 10 lines of metrics
            lines = response.text.split("\n")[:10]
            print("\n".join(lines))
        else:
            print(f"FAILED: Status {response.status_code}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    print(f"Starting LiteLLM Gateway Testing against {GATEWAY_URL}...")
    test_health()
    test_authentication_failure()
    test_chat_completions()
    test_embeddings()
    test_metrics()
