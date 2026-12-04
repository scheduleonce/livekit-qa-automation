import json
from types import SimpleNamespace

from src import llm_judge


def test_judge_conversation_returns_normalized_response(monkeypatch):
    response = SimpleNamespace(
        choices=[
            SimpleNamespace(
                message=SimpleNamespace(
                    content=json.dumps(
                        {
                            "success": True,
                            "reasoning": "  All required outcomes passed.  ",
                            "details": [
                                {
                                    "id": "message-captured",
                                    "passed": True,
                                    "rationale": "  Message was captured.  ",
                                }
                            ],
                        }
                    )
                )
            )
        ]
    )
    client = SimpleNamespace(
        chat=SimpleNamespace(
            completions=SimpleNamespace(create=lambda **kwargs: response)
        )
    )
    monkeypatch.setattr(llm_judge, "_get_azure_openai_client", lambda: client)

    result = llm_judge.judge_conversation(
        [{"role": "assistant", "content": "Your message has been recorded."}],
        [{"id": "message-captured", "description": "Capture the message."}],
    )

    assert result == {
        "success": True,
        "reasoning": "All required outcomes passed.",
        "details": [
            {
                "id": "message-captured",
                "passed": True,
                "rationale": "Message was captured.",
            }
        ],
    }
