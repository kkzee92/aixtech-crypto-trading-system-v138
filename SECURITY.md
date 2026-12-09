# Security Policy (v138)

This is a paper-only research system. No live trading, no fund custody, no withdrawal capabilities.

## Supported Versions
- v138: current research baseline with enhanced indicators and security.

## Reporting a Vulnerability
Please open a private issue or contact the repository owner. Do not disclose secrets or exploit details publicly.

## Key Practices
- Never commit secrets. Use environment variables or a secrets manager.
- Rotate HMAC keys immediately in any non-demo deployment.
- Review all external data feeds.
- Keep dependencies pinned and scanned.
