# Contributing

Bug reports, documentation improvements and focused pull requests are welcome.

1. Create your own repository from the template or fork this project.
2. Use Python 3.11–3.13 and a fresh virtual environment.
3. Install dependencies: `python -m pip install -r requirements.txt`.
4. Create a branch and make one coherent change.
5. Run `python -m unittest discover -s tests -v` and `python -m pip check`.
6. Open a pull request explaining the behavior change and validation.

Never include real bot tokens or private chat contents in issues, logs or tests.
Keep examples token-free and mock Telegram/Wikipedia network calls in tests.
Respect other contributors; discuss technical disagreements constructively.
