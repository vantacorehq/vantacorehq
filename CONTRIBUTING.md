# Contributing

Thanks for taking the time to improve VantaCore profile infrastructure.

## Before opening a change

- Keep changes focused and explain the engineering reason.
- Prefer small, reviewable commits.
- Do not add generated counters, benchmark numbers, or claims that cannot be reproduced.
- Keep SVGs valid, accessible, and reasonably small.
- Never commit credentials, tokens, private keys, or personal data.

## Pull requests

Include:
1. What changed and why.
2. How the change was checked.
3. Any visible impact on the profile or engineering site.

Run the offline profile tooling tests before submitting a change:\n\n```bash\npython -m unittest discover -s .github/scripts -p 'test_*.py' -v\n```\n\nThe profile validation workflow must pass before a change is considered ready.
