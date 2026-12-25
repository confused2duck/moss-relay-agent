# Relay
Run python test.py for local recovery tests; python relay.py creates and processes a synthetic case with local fixture outputs.
Resume: python relay.py --resume TASK_ID
Live Moss run after free credits are confirmed: set MOSS_PROJECT_ID, MOSS_PROJECT_KEY, MOSS_MODEL, MOSS_FREE_CREDITS_CONFIRMED=yes as environment variables; python relay.py --moss. To resume a live task, include both --moss and --resume TASK_ID.
Never commit credentials or relay.sqlite. Live path uses documented OpenAI-compatible streaming endpoint. Not tested against Moss yet. The fixture makes no network request and sets TTFT null.
PRD.md and architecture.mmd are architecture-round drafts. No actual submission or deployment yet.
