---
tags: [planning, blockers]
status: blocked
---

# Open Issues — Blockers

All on `JeSaisPaz/GT-PSP-Decomp`. **PhysicX mod code is blocked until these are resolved.** Prep work (docs, decoding, tooling, [[API Proposal]] design) continues meanwhile.

| Issue | Topic | Blocks |
|---|---|---|
| [#8](https://github.com/JeSaisPaz/GT-PSP-Decomp/issues/8) | GTTS API exposes only 5 global multipliers | Everything beyond global scaling |
| [#9](https://github.com/JeSaisPaz/GT-PSP-Decomp/issues/9) | No telemetry API | Validation, tuning feedback loop, any closed-loop control |
| [#10](https://github.com/JeSaisPaz/GT-PSP-Decomp/issues/10) | Tire math hardcoded lookup curves | **Phase 2 tire model (primary blocker)** |
| [#11](https://github.com/JeSaisPaz/GT-PSP-Decomp/issues/11) | Suspension params not exposed | Phase 3 |
| [#12](https://github.com/JeSaisPaz/GT-PSP-Decomp/issues/12) | LSD params not exposed | Phase 3 |
| [#13](https://github.com/JeSaisPaz/GT-PSP-Decomp/issues/13) | Raw hook capabilities unclear | Determines what's possible at all |
| [#14](https://github.com/JeSaisPaz/GT-PSP-Decomp/issues/14) | Physics tick rate undocumented | Any rate-dependent mod logic (filters, integration) |

## Resolution path

Owner (JeSaisPaz) resolves issues → we re-read [[GTTS API]] current state → finalize [[API Proposal]] → implement [[Roadmap]] Phase 2.

Related: [[GTTS API]], [[API Proposal]], [[Roadmap]]
