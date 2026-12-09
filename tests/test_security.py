from crypto_trading.security import redact_secrets

def test_redact_basic():
    text = "api_key=sk-abcdefghijklmnopqrstuvwxyz123456"
    redacted = redact_secrets(text)
    assert "sk-" not in redacted or "REDACTED" in redacted
