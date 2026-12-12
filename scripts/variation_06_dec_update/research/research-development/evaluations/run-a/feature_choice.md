I’d start with a small offline prototype, after a short check that it addresses a blocked task. I would keep the rest of the week conditional on that check.

Two offline requests and one sharing request give offline a slight lead in reported interest. They do not tell us how often either problem occurs, how painful it is, or how much the rest of your users care. A single sharing request from someone who cannot use the app without a teammate could change the choice.

Use a qualitative comparison. A numerical priority score would require reach, benefit, and engineering estimates that you do not have.

| Option | What we know | What could change the choice |
|---|---|---|
| Small offline workflow | Two users asked for it. | Whether they need to read saved notes, write new ones, or edit and sync existing notes; how often connectivity blocks them; effort in your current app. |
| Team sharing | One user asked for it. | Whether they need to send a copy, grant ongoing access, or edit together; whether this blocks an essential task; effort in your current app. |
| Keep the app as it is while checking the need | Costs some of the one-week budget and postpones a feature. | May avoid building the wrong version of either feature. Check whether an existing workflow already solves the request. |

Before committing, answer these three questions. They are recorded here for follow-up; I have not contacted anyone.

1. What outcome matters most this month: helping current users keep using the app, attracting teams, or something else?
2. What task failed for each requester, how often, and what did they do instead?
3. What platform and storage/sync setup does the app use, and what can you safely complete and check in the remaining time?

For a five-workday week, I propose these budget caps, not engineering estimates:

- Day 1: You review the three requests and any existing support notes. Record the blocked task and intended outcome. Obtain answers to the questions above if you choose to follow up. No analytics installation is required to make this first comparison.
- Day 2: You or the implementer inspect the relevant code and estimate the smallest useful version of each option. Check data loss, access control, and support consequences where relevant. Stop the build plan if neither version fits the remaining three days.
- Days 3–5: Build and check only the small version supported by that review. Offline stays my provisional first candidate. If the request is only to read previously opened notes, test that exact behavior without a network. If users need offline editing, include a clear save/reconnect behavior and evidence that notes survive it before calling that version complete. Those are conditional requirements; the intended workflow is still unknown.

Choose sharing instead if the evidence shows a stronger blocked task and a feasible small version. Choose neither build if the requests remain vague or both versions exceed the week. Record what you learned and the smallest next step.

A technical demo would show whether the chosen behavior works in its tested conditions. Ask the original requester to try the same task before claiming the feature solves their problem. Keep a separate record of your decision to ship it. Stop or reduce scope if the work threatens saved notes or another user's access.

My recommendation is provisional offline investigation and a bounded prototype. Your feature choice is still pending. This response completes planning only; it does not authorize or claim implementation, outreach, a user test, or release. Reopen the choice when task severity, frequency, effort, or the app's direction changes.

Record: `RDA-A-FEATURE-v1`, 2026-10-17. Route: `04_feature_planning.md`. Decision and receiving owner: you, the app owner. Source F1: the supplied fixture request, containing 40 users, two offline requests, one sharing request, one available week, and no analytics. No app code, request transcripts, or user records were inspected. This is an invented exercise, not evidence about a real app.
