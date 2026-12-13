import json

import pytest
from agent.usage import Usage
from campaign_ai import Gemini, Verdict
from google.genai import types


def test_mock_transport_and_cache(monkeypatch, tmp_path):
    monkeypatch.setenv("GEMINI_API_KEY", "test-credential")
    monkeypatch.setenv("GEMINI_MODEL", "gemini-3.5-flash-lite")
    monkeypatch.setenv("LLM_MAX_COST_USD", "5")
    usage = Usage()
    ai = Gemini(usage, tmp_path)

    def respond(*_args, **_kwargs):
        return types.GenerateContentResponse.model_validate(
            {
                "candidates": [
                    {
                        "content": {
                            "role": "model",
                            "parts": [{"text": json.dumps({"accepted": True, "feedback": "valid"})}],
                        }
                    }
                ],
                "usage_metadata": {"prompt_token_count": 17, "total_token_count": 26},
            }
        )

    monkeypatch.setattr(ai.client.models, "generate_content", respond)
    assert ai.ask(Verdict, "audit", {"n": 1}).accepted
    assert ai.ask(Verdict, "audit", {"n": 1}).accepted
    assert usage.cache_hits == 1 and usage.calls == [("Google", ai.model, 17, 9)]
    assert ai.cost == pytest.approx(0.0000276)
    monkeypatch.setenv("LLM_MAX_COST_USD", "0")
    with pytest.raises(RuntimeError, match="cost threshold"):
        ai.ask(Verdict, "audit", {"n": 2})
    ai.client.close()
