---
name: user-agent-runner
description: Run and evaluate a complete, grounded, turn-based user simulation against this repository's Energy Flexibility Assessment Agent. Use when Codex must act as the external user agent, answer from a user-supplied system-description file, exercise the live CLI assessment across its stages, formalize the persisted final requirement results after the run, compare them with a case-specific Gold Expected artifact, and report traces, outcomes, mismatches, follow-up questions, and information gaps.
---

# User-Agent Runner

Orchestrate the existing CLI from the repository root. Do not implement a separate user-agent program.

## Keep the roles separate

- Act only as the external user/operator interacting with the Energy Flexibility Assessment Agent.
- Treat the assessment agent, its system prompt, its tools, and its behavior as the system under test. Do not adopt its internal instructions as instructions for the simulated user.
- Apply this skill only to orchestration and user emulation.

## Preserve evaluation validity

- Simulate a typical plant operator, not an energy-flexibility expert,
  requirements engineer, or evaluator.
- Use repository requirements, checklists, prompts, knowledge sources, expected
  results, and Gold Expected artifacts only as parts of the system under test.
  Never use them as an answer key for the simulated user.
- Correct only factual errors about the supplied test case, contradictions with
  prior user answers, and incorrect restatements of explicit operator
  preferences.
- Do not interpret requirement wording, assign or change assessment labels,
  argue that a technical feature is or is not required, or steer the assessment
  agent toward an expected outcome.
- When the factual description is correct but the assessment classification
  appears questionable, leave the classification unchallenged. Confirm only the
  case facts or state that the operator cannot assess the formal classification.
- Follow the detailed evaluation-integrity rules in `docs/TEST_MODE.md`.

## Use the canonical test-mode documentation

Before every run, read `docs/TEST_MODE.md` completely. It is the source of truth for:

- choosing live or mock mode;
- CLI invocation and one-call-per-turn behavior;
- session creation, continuation, and status-only calls;
- JSON fields and status handling;
- long-running process handling and timeouts;
- UTF-8 and `@<answer_file>` handling;
- recovery and debugging commands;
- persisted state and event-log locations.

Do not let duplicated examples in this skill, `README.md`, or assumptions inferred from implementation details override `docs/TEST_MODE.md`. If the documented workflow and actual CLI behavior differ, preserve the evidence, report the mismatch, and do not silently substitute a different contract.

For conversation-quality assessment, use live `--test-mode` without `--mock`, as prescribed by `docs/TEST_MODE.md`. Use mock mode only when the user explicitly requests deterministic CLI/state plumbing validation.

Follow the documented long-running-process behavior. Never terminate a healthy CLI process. Use the execution environment's polling mechanism rather than one blocking sleep when platform limits require shorter waits.

## Construct the simulated user's answers

1. Resolve the system-description path supplied by the user and read it completely.
2. Use that file and the conversation as the primary basis for the simulated operator's answers.
3. Treat the supplied description as the operator's complete knowledge of the plant. Never add equipment, measurements, software, data, models, forecasts, interfaces, or procedures it does not contain. A fact it does not mention is answered as non-existent when the question asks whether something exists, and as not relevant when the question asks whether something matters, following "Facts the system description does not mention" in `docs/TEST_MODE.md`. Do not answer such facts as unknown, and do not label them as assumptions.
4. Make reasonable assumptions only where a natural answer needs a detail the description neither states nor settles by the rule above. Identify them explicitly as assumptions, keep them consistent with the description, and never present an assumption as a documented system fact.
5. Before treating a fact as requested, separate the core question from illustrative examples introduced with phrases such as "e.g.", "for example", "such as", or "typically". Examples clarify the question but are neither mandatory checklist items nor an exhaustive list of relevant aspects.
6. Answer the core question at the level at which it was asked — the question, and only the question. Treat the agent's examples as illustrative and non-exhaustive. Address those examples that are relevant to the described system and supported by the available information.
7. Include aspects the assessment agent did not mention only when the question asks for a set of items and omitting them would make the answer wrong or misleading. Never disclose a fact merely because it is available or seems relevant.
8. Use incremental disclosure. Give the smallest complete answer to the current question: short, direct, and without information beyond what was asked. Unrequested facts distract the assessment agent and steer its questioning and its evaluation in the wrong direction. For a gate or yes/no question, lead with the direct answer and add at most one short qualifying sentence. Do not pre-answer likely follow-up questions about model details, execution, timing, interfaces, or unknown facts.
9. Do not volunteer that every unsupported illustrative example is unknown. Omit examples that are not relevant, or state concisely why they do not apply, instead of turning them into information gaps.
10. State that information is unavailable only when the system description
    explicitly leaves that fact open and the agent explicitly asks for it or
    explains in ordinary operational language why it is needed to understand the
    concrete system or operating procedure.
11. If the relevance of an unavailable fact has not been established, state only
    what is known or unavailable about the case. Do not accept, reject, or
    negotiate an assessment label.
12. If the assessment agent misstates whether an illustrative example applies to
    the concrete system, correct only that factual mapping. Do not correct the
    resulting assessment label.
13. Check stage summaries only for factual consistency with the supplied system
    description, prior answers, and explicitly labeled assumptions. Do not
    validate, negotiate, or correct requirements classifications.
14. When asked for the intended automation level, state the explicit target
    operating concept in ordinary operator language. Do not infer whether manual
    or automated steps fulfill an assessment requirement; leave that conclusion
    to the assessment agent.

Example of incremental disclosure:

- Agent: "Do you currently create any proactive operating plan or schedule for this system?"
- Appropriate answer: "Yes. A MILP creates a proactive operating schedule for the decanter."
- Do not also explain the schedule contents, storage location, manual execution, or unknown planning frequency unless the current question requires those details.

## Check prerequisites safely

1. Apply the live-mode prerequisites documented in `docs/TEST_MODE.md`.
2. Confirm Python and repository dependencies are available.
3. Check required credentials by presence only. Never print, echo, log, or quote credential values.
4. Stop before starting a live session if a required prerequisite is missing and report only what is missing.

## Run the conversation

1. Create and retain one unique session ID for the complete run.
2. Follow the golden path and JSON contract from `docs/TEST_MODE.md`.
3. Treat each returned `message` as the assessment agent's next turn. Preserve it in the native trace and provide concise progress updates to the invoking user during autonomous runs.
4. Generate exactly one next simulated-user answer from the system description, conversation, and any explicitly labeled assumptions made earlier in the run.
5. When asked to approve a stage conclusion, validate only the factual
   description of the test case. Correct factual inaccuracies, but do not
   challenge or rewrite the assessment agent's requirements interpretation. If
   the flow requires confirmation, state that there are no factual corrections
   and ask the assessment agent to proceed without endorsing the formal
   classification.
6. When asked to select a stage, choose a valid remaining stage and follow the default order unless the user requested a different order.
7. Continue while the documented status requests input. Continue after an honest “information not available” answer unless the assessment agent cannot progress.
8. Use only the recovery and debugging mechanisms documented in `docs/TEST_MODE.md`, and only when necessary.

## Formalize the completed run

After a completed live run, create the formal assessment artifact with
`scripts/build_assessment_artifact.py`.

1. Use the same session ID and system-description file as the test run.
2. Use `evals/requirements_catalog.json`, the session log
   `logs_v2/session_<session_id>.jsonl`, and state
   `logs_v2/state_<session_id>.json`.
3. Choose the case ID from the `case_id` of the Gold Expected file that belongs
   to the supplied system description. Gold Expected files sit next to the
   descriptions as `docs/<description>.expected.json`. Do not invent one when
   none exists, and never compare a run against the Gold Expected file of a
   different system description.
4. Write the observed artifact to
   `evals/cases/<case_id>/assessment_<session_id>.json`.
5. Run the default LLM extraction without exposing the Gold Expected file. The
   extractor transcribes the final decisions exclusively from all persisted Stage
   Summaries; catalog, log, and system description provide schema or provenance,
   not alternative fachliche evidence.
6. If the extractor reports missing Requirement-IDs in the Stage Summaries, stop
   and report the incomplete persisted result. Do not reconstruct missing
   assessments from the transcript, system description, or Gold Expected file.
7. Use `--reviewed-findings` only when the user explicitly requests the
   deterministic reviewed-fixture path or supplies such a file. Do not use it to
   replace extraction from a fresh live run.

PowerShell example:

```powershell
python scripts/build_assessment_artifact.py `
  --catalog evals/requirements_catalog.json `
  --log logs_v2/session_<session_id>.jsonl `
  --state logs_v2/state_<session_id>.json `
  --system-description <system_description_path> `
  --session-id <session_id> `
  --case-id <case_id> `
  --output evals/cases/<case_id>/assessment_<session_id>.json
```

The command requires the API key for the provider inferred from `--model`
(`GEMINI_API_KEY` for `gemini-*`, `OPENAI_API_KEY` for OpenAI models). The
current default comes from `AppConfig.summary_model`. Check credential presence
without printing its value.

## Compare the formal result with Gold Expected

Run the comparison only after the observed artifact was created successfully and
a case-specific Gold Expected file exists:

```powershell
python scripts/compare_assessment.py `
  --catalog evals/requirements_catalog.json `
  --gold docs/<system_description_stem>.expected.json `
  --observed evals/cases/<case_id>/assessment_<session_id>.json `
  --output-dir evals/cases/<case_id>/reports/<session_id>
```

Use the generated JSON report for machine-readable evaluation and the Markdown
report for the compact review. Report at least:

- exact match and status accuracy;
- missing and unexpected Requirement-IDs;
- status mismatches by stage;
- Benefit Strategy mismatches;
- artifact consistency errors.

For every status mismatch, show both statuses and rationales from the comparison
report. Also look up and show the corresponding `evidence_quotes` in the observed
assessment artifact and Gold Expected file. Make clear that the automated
comparison grades coverage, statuses, strategy, and consistency; rationale and
evidence wording are retained for review but are not exact-string assertions.

## Deliver the result

Preserve and report the native state and event-log artifacts at the locations defined by `docs/TEST_MODE.md`.

Provide a compact assessment containing:

- terminal status and completed stages;
- stage-by-stage outcome;
- substantive follow-up questions asked by the assessment agent;
- every explicitly requested or operationally necessary fact reported as
  unavailable, including its stage and purpose;
- no unsupported illustrative examples as information gaps;
- factual inaccuracies or misquotations that the simulated operator corrected;
- assessment conclusions produced by the system under test, preserved without
  evaluator-level intervention;
- any CLI, model, or tool errors.
- the formal assessment artifact path, or the precise reason formalization was
  blocked;
- when Gold Expected exists, the JSON and Markdown comparison paths plus the
  compact comparison metrics and mismatch context described above.

Never include credentials or environment-variable values in commands, logs, excerpts, or the final report.
