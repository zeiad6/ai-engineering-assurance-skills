# Course and Lecture Findings

Observations below come from publicly accessible courses and lectures. Metadata and page structure
were verified on 2027-01-01 (HTTP fetch, YouTube metadata via `yt-dlp`, subtitles downloaded where
available). Transcripts were used for timestamps and paraphrased observations only; no transcript
text is reproduced in full. Every observation is traced to a failure ID and skill so it can be
tested in the evaluation harness. Low-evidence items say so.

**Conversion path used by this project:**

`Source → verified observation → failure ID → detection / repair step in a skill → evaluation scenario`

## C-01 — MIT OpenCourseWare 6.005 *Software Construction* (Spring 2016)

- Organization: MIT EECS / MIT OpenCourseWare.
- URL: <https://ocw.mit.edu/courses/6-005-software-construction-spring-2016/>
- Readings index verified at `/pages/readings/` (page title returned "Readings | Software Construction...").
- Available material: lecture notes and readings; no video transcript extracted for this pass.
- Verified reading topics from the index page include: "Static Checking vs Dynamic Checking",
  "Testing and Specifications", "Testing Client/Server Code", "Testing and Abstract Data Types",
  "Code Review" area, "Mutability", "Equality of Mutable Types", "Interfaces", "Concurrency in Practice",
  "Concurrency is Hard to Test and Debug".
- Observations:
  1. Specifications and tests are taught together: a spec is only meaningful when tests map to observable
     behaviour. → F-REQ-02, F-TEST-02.
  2. Concurrency defects are explicitly described as hard to test and debug, requiring deliberate design
     and targeted tests rather than random execution. → F-DATA-03, F-PERF-02, F-TEST-03.
  3. Static checking catches classes of defects before execution; dynamic checking (tests) covers the rest.
     → F-API-02, F-IMPL-04.
- Limitations: university course material from 2016; examples use Java and older tooling. Used for
  engineering principles, not current tool syntax.

## C-02 — MIT *Missing Semester* (2026) — "Debugging and Profiling" and related lectures

- Organization: MIT (Missing Semester course).
- Course site: <https://missing.csail.mit.edu/> (verified 2026 lecture index: `debugging-profiling`,
  `code-quality`, `shipping-code`, `agentic-coding`, `qa`, `security`, `version-control`, and others).
- Lecture: "Lecture 4: Debugging and Profiling", YouTube `8VYT9TcUmKs`, channel *Missing Semester*,
  uploaded 2026-01-25, 4,389 s, <https://www.youtube.com/watch?v=8VYT9TcUmKs> (subtitles downloaded).
- Observations with timestamps:
  - ~10:09 — print debugging changes timing ("has to stop and write a bunch of characters out... that
    small delay can sometimes cause...") so it can hide timing-sensitive bugs; observation method can
    alter the failure. → F-DEBUG-02, F-TEST-05.
  - ~11:20 — tool choice depends on whether you can reproduce the problem; reproduction is a precondition
    for effective debugging. → F-DEBUG-02.
  - ~22:06 — record/replay (`rr`) is useful for flaky tests and crashes that are hard to reproduce.
    → F-TEST-05, F-DEBUG-02.
  - ~50:36 — sanitizers (including thread/race detectors) exist for concurrency bugs. → F-PERF-02, F-DATA-03.
  - ~53:41 — write minimal reproducers to shrink a failing case. → F-DEBUG-02.
- Related verified lecture pages: `code-quality` lists "Code coverage", "Continuous deployment", and
  "Limitations"; `debugging-profiling` lists "Printf Debugging and Logging", "Debuggers", "System Call
  Tracing", "Memory Debugging", "AI for Debugging", "Timing". The "Limitations" item under coverage and
  "AI for Debugging" both support the rule that coverage numbers and AI suggestions are fallible inputs,
  not proof. → F-TEST-01, F-TEST-04, F-DOC-02.
- Limitations: lecture is about general debugging tools, not AI coding agents specifically.

## C-03 — "How To De-Slop A Codebase Ruined By AI (with one skill)" — Matt Pocock

- Channel: Matt Pocock. Uploaded 2026-04-29. Duration 679 s.
- URL: <https://www.youtube.com/watch?v=3MP8D-mdheA> (subtitles downloaded).
- Observations:
  - ~2:59 — references John Ousterhout's *A Philosophy of Software Design* as the basis for evaluating
    an AI-modified codebase; the presenter builds an "improved codebase architecture skill". This is a
    practitioner demonstration, not a controlled study.
  - ~5:00–6:18 — describes low-quality structure as logic scattered across many modules ("poor locality"),
    contrasted with "deep modules". → F-ARCH-01, F-ARCH-02, F-ARCH-03.
  - ~7:17 — the agent produced two competing design options and asked the human to choose; the presenter
    notes ambiguity in the request. → F-REQ-04, F-REQ-05.
  - ~10:07 — "the deeper you get those modules..." frames architectural deepening as the goal of review.
    → F-ARCH-01.
- Limitations: single practitioner workflow in a frontend/TypeScript codebase; no measurement of defect
  rates. Used only to support the architecture-review failure class, where the authoritative source
  remains `google_eng_practices` and `_ai_builds_we_analyze_`.

## C-04 — "3 Problems with AI-Generated Code" — Programming with Mosh

- Channel: Programming with Mosh. Uploaded 2024-11-15. Duration 520 s.
- URL: <https://www.youtube.com/watch?v=BGZB9dn0GV4> (subtitles downloaded).
- Observations:
  - ~1:34 — refers to "a recent study by up level" (as transcribed) on AI code; the study is not named
    precisely enough to verify, so it is not used as evidence.
  - ~3:35 — claims more churn and duplicated code reduce software reliability; consistent with the peer
    literature but stated as commentary here, not measurement. → F-ARCH-03, F-DEBUG-05.
  - ~5:19 — stresses that code generation is not only about speed but about security and correctness.
    → F-SEC-01..F-SEC-06.
- Evidence weight: **low** (educational commentary). Not used to justify any taxonomy frequency claim;
  listed for transparency about sources reviewed.

## C-05 — "TDD, Where Did It All Go Wrong" — Ian Cooper (DevTernity)

- Speaker: Ian Cooper; channel DevTernity Conference; uploaded 2017-12-20; duration 3,835 s.
- URL: <https://www.youtube.com/watch?v=EZ05e7EMOLM>. Metadata and description verified; subtitles were
  not retrieved in this pass (no caption track downloaded).
- Verified description claim: common TDD practice diverged from Kent Beck's original rules after
  widespread second-hand interpretation ("many of them propagated misunderstandings of Kent's original
  rules").
- Use in this project: acknowledged as background for behaviour-oriented testing (F-TEST-02); **not**
  cited for specific procedural claims because the transcript was not inspected. The concrete test-quality
  rules in `test-quality-assurance` come from `fowler_test_pyramid` and `engineering_control`.

## C-06 — "OWASP Top Ten Proactive Controls" — Jim Manico

- Channel: All Hacking Cons; uploaded 2023-12-12; duration 3,206 s.
- URL: <https://www.youtube.com/watch?v=FcaHiOD9iu8> (subtitles downloaded). Description notes the talk
  originates from an OWASP AppSec California session.
- Observations with timestamps:
  - ~5:02 — "let's parameterize our queries" frames parameterization as the first fix for injection.
  - ~5:36–6:53 — demonstrates SQL injection via concatenating single quotes into an UPDATE statement
    against the user table; shows the crafted input reaches the database.
  - ~9:12–10:25 — says parameterized queries (`?` placeholders) are "relatively easy" and "fix the root
    cause"; connects a stored value to later rendering in a news article (stored-content injection).
    → F-SEC-02, F-DEBUG-01.
  - ~10:25–11:42 — describes an image-load path where user-controlled input is loaded, illustrating
    untrusted input reaching a resource loader. → F-SEC-02, F-SEC-01.
- Limitations: older AppSec conference talk; examples are instructor demos. Used to support
  parameterized-query and input-tracing procedures, which are also covered by `owasp_asvs`.

## C-07 — "Clean Architecture – How to Quantify Component Coupling" — Coding Blocks podcast

- Channel: Coding Blocks; uploaded 2018-01-25; duration 8,163 s.
- URL: <https://www.youtube.com/watch?v=gikitUeJW6I> (subtitles downloaded). Episode discusses Robert
  Martin's *Clean Architecture* coupling metrics.
- Observations:
  - ~5:00–9:21 — discussion of component release/reuse and what it means for a component to depend on
    another; sets up coupling metrics. → F-ARCH-02, F-ARCH-03.
  - ~13:36–16:00 — discusses packaging units ("releasable components") and build/deploy artifacts.
    → F-CI-02.
  - ~17:08 — compares release units (jars) across Java and .NET, i.e., artifact boundaries.
- Limitations: long discussion podcast, not a study; transcript is conversational. Used only as
  background that component boundaries and coupling are quantifiable review targets.

## C-08 — GitHub Skills, Test Automation University, Stanford SEE

- <https://skills.github.com/> verified reachable (HTTP 200). Interactive GitHub courses; individual
  course list was not parsed in this pass, so no specific course is cited.
- <https://testautomationu.applitools.com/> verified reachable (HTTP 200). Course catalogue not parsed;
  no specific TAU course is cited.
- <https://see.stanford.edu/> verified reachable (HTTP 200). No specific lecture is cited.
- These platforms are listed in the source registry as available for future extraction; nothing in the
  taxonomy depends on unverified course names.

## Synthesis: what the courses change in the skills

| Observation (source) | Failure IDs | Skill procedure it informs |
| --- | --- | --- |
| Observable behaviour + spec are tested together (C-01) | F-REQ-02, F-TEST-02 | Acceptance criteria must name a testable observation before implementation |
| Observation can mask the defect (C-02 10:09, 11:20) | F-DEBUG-02, F-TEST-05 | Reproduction record captured before any instrumentation that alters timing |
| Record/replay and sanitizers for flaky/concurrent bugs (C-02 22:06, 50:36) | F-TEST-05, F-DATA-03, F-PERF-02 | Flaky-test loop and concurrency checks in testing/data skills |
| Coverage/AI suggestions are inputs, not proof (C-02 pages) | F-TEST-01, F-TEST-04, F-DOC-02 | Completion gate requires observed command output, not coverage or model claims |
| Minimal reproducers (C-02 53:41) | F-DEBUG-02 | Systematic debugging step 1: shrink to the smallest failing command |
| Scattered logic / poor locality (C-03) | F-ARCH-01, F-ARCH-02, F-ARCH-03 | Architecture review checks for duplicated logic and misplaced responsibilities |
| Parameterized queries fix root cause of injection (C-06 5:02–10:25) | F-SEC-02 | Security skill traces sources to sinks; requires parameterization and a metacharacter test |
| Untrusted input loaded as a resource (C-06 10:25–11:42) | F-SEC-01, F-SEC-02 | Path/URL inputs canonicalized and authorized |
| Release units and component coupling (C-07) | F-ARCH-02, F-CI-02 | Compatibility and packaging checks include artifact boundaries |

## Extraction gaps

- No full transcript was captured for EZ05e7EMOLM, Coursera, edX, QCon, or GOTO in this pass. The page
  and search APIs for some of these platforms require interactive sessions or block scripted access;
  they are **not** claimed as inspected.
- NotebookLM was not available for source interrogation because no Google profile is authenticated on
  this host (`nlm login` requires interactive browser OAuth). See `docs/NOTEBOOKLM.md`.
