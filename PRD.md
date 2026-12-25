# Relay — interruption-resilient incident handoff agent
MOSS Inference Hackathon · Bengaluru · Long-Horizon Agents track

## Problem
Customer support and operations cases can span shifts, tools and intermittent network connections. Re-running a completed stage wastes time and risks sending contradictory communications. Relay builds a traceable internal handoff, resumes after interruption and never sends a customer message without human review.

## Users and scope
Support lead, incident coordinator and next-shift analyst. Synthetic case inputs only for the competition demo. A future authorized connector may retrieve ticket data, but the current MVP consumes only supplied notes.

## Functional requirements
1. Generate incident triage, evidence summary and handoff in distinct stages.
2. Commit each successful stage to persistent task state; a failed stage leaves the previous checkpoint unchanged.
3. Resume after restarting the process without repeating a committed stage.
4. Mark unavailable logs or details unknown; recommend next steps rather than making unsupported promises.
5. Keep all drafts internal and require human review. No external writes.
6. Use Moss Inference for model-backed stages; preserve server-only credentials and stream output.
7. Benchmark measured time-to-first-content-token and total duration with 30 identical synthetic test requests per configuration where free credits permit. Record p50/p90, errors, environment and model; do not claim sub-200ms unless measured.

## Architecture
User-provided case → server-side task controller → load SQLite checkpoint → Moss inference (triage/evidence/handoff) → validate returned text → atomic checkpoint commit → next stage → human review.
On failure: retain previous checkpoint → user resumes → retry only failed stage. Since all model calls are advisory no external business action is repeated. For production, add per-task leases; concurrent invocations may duplicate model requests.

## Demo acceptance criteria
- Restart after triage, resume at evidence, validate unchanged triage.
- Inject simulated transport failure, verify stage does not advance.
- Use actual Moss streaming for the final demonstration; show recorded TTFT and decision history.
- Compare against local fixture only for recovery mechanics, not inference speed.
- No real credentials in repository, no real customer records, no external messages.

## Submission readiness
Round 1: upload this PRD and architecture diagram on HiDevs when platform opens. Claim free Moss credits via the organizer's Discord; confirm entitlement. Build stage: integrate live model results and benchmark using free credits, package public code link and demo. Finale Jan 24, 2027, Bengaluru. Payout timing unverified.
References: https://moss-inference-hackathon-blb.devpost.com/rules ; https://docs.moss.dev/docs/inference/authentication ; https://docs.moss.dev/docs/production/deployment
