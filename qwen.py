import requests


def send_qwen_message(user_input):
    response = requests.post(
        "http://localhost:11434/api/chat",
        json={
            "model": "qwen3:0.6b",
            "messages": [
                {
                    "role": "user",
                    "content": user_input
                }
            ],
            "stream": False
        },
        timeout=60
    )

    response.raise_for_status()

    return response.json()["message"]["content"]