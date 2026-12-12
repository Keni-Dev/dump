# Backend exposure checks

Checked on **2026-12-11**. Recheck after **2027-03-11**: if today is later, open the vendor's page again before relying on a line, or write "not confirmed, check before relying on it".

Use this when the app has a backend that holds user data. Run it **before any outside tester gets in**, and again after any step that changes database access rules.

A backend is the server side of the app: the database, sign-in and file storage. Access rules decide which user may read or change which data. The danger is simple: an app can work perfectly for its owner while its rules let any user read everyone's data.

This file is a short list of checks. It is not a full security review. For that, use `master-prompts/security-audit-prompt.md`.

Every check gets a mark: **passed**, **failed** or **not run** (with the steps to run it). Reading the rules is not the same as testing them: a rule found by reading is "not run (found in code)" until the two-user test has been done.

## The two-user test (this skill's own practice)

**This is this skill's own check. No vendor page that was read states it.** It follows from how the vendors say their rules work.

1. Create two test accounts, A and B. Use made-up data.
2. Signed in as A, create one of each kind of record the app has.
3. Signed in as B, try to read, change and delete A's records. Try through the app and, if you can, straight through the backend's own interface with B's sign-in.
4. Signed out, try the same.
5. Every try must fail. Any that works is a **failed** check, and no outside tester gets in until it is fixed.

Run it against a test project or test database, not against live data.

## Supabase

Source for every row unless another is named: supabase.com/docs/guides/database/postgres/row-level-security, checked 2026-12-11. The page shows no date of its own. "Row rules" below means what Supabase calls Row Level Security, or RLS: rules on a table that decide which rows each user can see or change.

| Check | What the vendor's page says | Kind |
|---|---|---|
| Row rules are turned on for every table the app can reach | Enable RLS on every table in an exposed schema. With RLS on and no rule written, the public key returns no data. | vendor rule |
| Older default permissions are removed | On projects that still have default grants for signed-out and signed-in roles, revoke them: rules alone do not remove grants. | vendor rule |
| Roles and permissions are not read from data the user can edit | The user can change their own `user_metadata`, so it must not decide what they may do. Use `app_metadata` or a protected table. | vendor rule |
| Views do not skip the row rules | A view runs with its creator's rights and skips RLS by default. On Postgres 15 or later, create it with `security_invoker = true`. | vendor rule |
| The secret key is only on a server | The secret key skips RLS. Keep it on a server, never in the app or the browser. | vendor rule |
| Update rules say what the changed row may contain | If the "with check" part is left out, the "using" part is applied to both. So leaving it out is not unsafe by itself. Writing it out is clearer. | this skill's advice |
| Functions that run with their creator's rights are looked at one by one | Such functions (called `security definer`) skip RLS when made by the usual admin role, and by default any role can call them. The vendor recommends the other kind (`security invoker`), which is the default. Source: supabase.com/docs/guides/database/functions, checked 2026-12-11. | vendor rule |

**Not confirmed, do not state as Supabase's rule:** that a rule written as `using (true)` is banned (it is risky on a private table, but the page does not discuss it); that the dashboard's "RLS enabled" label is not enough; that such functions must check the user's id or sit outside exposed schemas. These are reasonable habits. Label them as this skill's advice if you use them.

## Firebase

| Check | What the vendor's page says | Source, checked 2026-12-11 |
|---|---|---|
| The database is not in test mode | Test mode lets anyone in. Rules must be changed before going live. New databases in locked mode deny everything. | firebase.google.com/docs/rules/basics |
| "Signed in" is not used as "owner" | A rule of `request.auth != null` lets in **any** signed-in user. Rules for a user's own data compare the signed-in user's id with the owner's id. | firebase.google.com/docs/rules/basics |
| Keys in the app are the kind meant to be there | Firebase API keys only identify the project, and keys limited to Firebase services need not be secret. Data is protected by the rules. Review and restrict keys. A key for Google's Gemini API must never be in app code or added to a public key's allowed list. | firebase.google.com/docs/projects/api-keys |
| App Check is not counted as a fix for open rules | App Check confirms that requests come from the real app. It is an extra layer beside sign-in. The page does not say it replaces rules. | firebase.google.com/docs/app-check |

**Not confirmed:** whether anonymous sign-in users pass `request.auth != null` (the pages read do not say); how read and write rules on a parent pass down to its children in the Realtime Database (the page read only implies it); that a key should be locked to a web address. Check Firebase's pages before relying on any of these.

## Other backends

Nothing was checked for other backends. Run the two-user test, keep full-access keys on a server, and write "the vendor's rules were not checked" in the report.

## What to say in the report

- Which checks ran, each with its mark.
- That the two-user test is this skill's own practice.
- That these checks lower the risk of exposed data. They do not prove the backend is safe.
- No story about another company's leak as proof of anything.
