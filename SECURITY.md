# Security policy

This is a design-stage project with no supported production releases yet.

Report suspected vulnerabilities using GitHub private vulnerability reporting if enabled. Otherwise contact AgenticIdaho@gmail.com to arrange a confidential reporting channel; do not send credentials, church configurations, personal information or sensitive recordings in email or public issues. Do not test against a church or third-party system without permission.

## Security requirements
- Explicit local pairing, scoped credentials, revocation and no public network exposure by default.
- Model outputs are untrusted; deterministic validation limits commands to approved slide IDs from the active presentation.
- Observe-only by default; manual changes suspend automation until rearmed. Loss of confidence, connection or audio halts automatic commands.
- No arbitrary shell commands, filesystem access or network requests from model output.
- No secrets in code or logs; verify model hashes and release integrity. Use least-privilege CI and review third-party changes.
- Test against a simulator before any live control. No real church data in public fixtures.

These are proposed safeguards, not verified implemented controls.
