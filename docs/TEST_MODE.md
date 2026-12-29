# Test Mode (turn-based CLI) vs. Interactive CLI

This project supports **two ways** of running the agent:

- **Interactive CLI (default)**: you run one command and chat in the terminal.
- **Test Mode (`--test-mode`)**: you run **one CLI call per turn**; each call prints **exactly one JSON object** (ideal for Cursor agent testing / automation).

## Which mode should you use?

Use this as a rule of thumb:

- **Conversation quality / content testing (recommended default)**: run **LIVE** (no `--mock`) in `--test-mode`.
  - This is the only mode that exercises the real LLM behavior: gating/skip logic, summaries, tool use, etc.
- **CLI plumbing / determinism only (exception)**: run with `--mock`.
  - This is only to validate state persistence, JSON output shape, and turn-by-turn mechanics.

## What is `--mock` mode?

`--mock` runs the project **without any LLM-provider API calls**.

- **Why it exists**: to test CLI workflow, state persistence, logging, and question sequencing **deterministically** and **without quota/keys**.
- **What it does**: uses the stage question files from `prompts/stages/*.txt` and advances through them in a simple, reproducible way.
- **What it does NOT do**:
  - It does **not** run real LLM reasoning/tools (knowledge search, requirements checking, summaries, stage conclusions, gating/skip logic).
  - It may **ask lines that were intended as internal notes** (e.g. “Only relevant if …”, “Assistant instruction …”) because it reads questions deterministically from the stage question text file.
  - Therefore, **do not use `--mock` to judge conversation smoothness or question relevance**.

## Interactive CLI (unchanged)

Run:

```bash
python main.py
```

Optional:

```bash
python main.py --mock
python main.py --script path/to/answers.txt
```

## Test Mode (turn-based)

### Concept

- A **session** is identified by `--session <id>`.
- The agent state is persisted to `logs_v2/state_<session_id>.json`.
- A trace log is written to `logs_v2/session_<session_id>.jsonl`.
- Each CLI call prints a single JSON object with:
  - `message`: the next assistant message to display
  - `status`: e.g. `awaiting_input`

**Performance Note:** When running in **Live mode** (without `--mock`), complex reasoning and tool usage can lead to response times of **30 seconds to 1 minute**. 

### Handling Long Execution Times (Automation Tip)

Even in Long Execution Times: NEVER kill or terminate the Process the agent is running in.
If you are using an automated agent (like the Cursor Agent) to call the CLI, the default tool timeout might be too short (e.g., 30s), causing the process to move to the background.

To prevent this and receive the result in a single turn, you should increase the tool's blocking timeout. 
- **In Cursor/Shell tool:** Set `block_until_ms` to `600000` (10 minutes).
- **In other environments:** Ensure your execution environment allows for at least 300s of processing time per turn.
- Use the 'sleep' command to wait for another 300s if there is no answer after 600 seconds. If there is no reply after the sleep command, inform the user instead of takin additional steps. 

### Golden Path (copy/paste)

This is the minimal workflow another agent can follow to test end-to-end:

```bash
# 1) Start: get the first assistant question (no --response!)
python main.py --test-mode --session demo

# 2) Answer: send one user message, get the next assistant question
python main.py --test-mode --session demo --response "Eine Destillationskolonne"

# 3) Answer again (repeat as often as needed)
python main.py --test-mode --session demo --response "Sie läuft nicht dauerhaft unter Volllast."
```

Automation rule of thumb:
- **Display** the returned JSON field `message` to the user.
- Send the user reply back as the next call’s `--response`.
- Continue while `status == "awaiting_input"`.

### Preserve evaluation integrity: simulate a non-expert operator

The automated user simulator represents a typical plant operator, not an
energy-flexibility expert, requirements engineer, or evaluator. The operator
knows the concrete plant and its operating procedures but does not know the
assessment rubric and must not correct how the assessment agent applies it.

The simulator's user-facing knowledge is limited to:

- the supplied system description;
- facts already stated in the conversation;
- ordinary operational knowledge that a real operator would reasonably have;
- explicitly labeled assumptions needed for a natural answer.

Access to repository files, prompts, requirement texts, checklists, knowledge
bases, expected results, or Gold Expected artifacts must not be used as an answer
key or to steer the simulated user's answers toward a preferred assessment.

#### Allowed corrections

Correct only factual errors about the concrete test case, such as:

- incorrect quantities, capacities, times, components, or process relationships;
- incorrect statements about available measurements, controls, interfaces, or
  operating procedures;
- contradictions with the supplied system description or an earlier user answer;
- incorrect restatements of an explicitly stated preference or target operating
  concept.

Example:

> Assessment agent: "The downstream dry-sludge container is emptied manually."
>
> Appropriate correction: "There are several downstream dry-sludge containers,
> not just one."

Stop after clarifying the case facts. Do not derive or suggest a requirements
classification from the correction.

#### Disallowed corrections

Do not:

- interpret, quote, or argue from requirement wording;
- decide whether a requirement is fulfilled, partially fulfilled, not fulfilled,
  unclear, or not applicable;
- argue that automation, integration, real-time operation, precision, or another
  technical property is or is not required by the assessment framework;
- identify double counting or overlap between requirements;
- use energy-flexibility expertise or repository knowledge to lead the assessment
  agent toward an expected result;
- correct an assessment merely because the simulator believes the evaluation
  framework was applied incorrectly.

Disallowed example:

> "The requirement only asks whether re-planning is possible. It does not require
> automation, so manual re-planning means the requirement is fully fulfilled."

This is an evaluator-level interpretation that a real non-expert operator would
not make and must not be sent during the simulation.

#### Responding to stage conclusions

When the assessment agent presents a stage summary or requirements evaluation:

1. Check only whether the factual description of the test case and the quoted
   operator statements are correct.
2. Correct factual inaccuracies and misquotations.
3. Do not validate, negotiate, or correct the resulting assessment labels.
4. If the case facts are correct but the agent asks the user to approve a formal
   classification, respond neutrally, for example:

   > "The described operating procedure is correct. I cannot assess the formal
   > requirements classification, and I have no factual corrections. Please
   > proceed with your assessment."

5. If the agent asks directly about an operational preference or target concept,
   answer factually without stating which assessment result should follow.

For example, the simulator may say:

> "Manual execution is explicitly accepted for this demo."

It must not add:

> "Therefore the requirement is fully fulfilled."

Potentially questionable interpretations are part of the observed test result.
Analyze them after the session; do not repair them through the simulated user.

### Facts the system description does not mention

The supplied system description is the operator's complete knowledge of the plant for the purpose of the assessment. A fact it does not mention is not an open question about the plant; it is a statement about the plant. The simulator must never add equipment, measurements, software, data, models, forecasts, interfaces, or procedures that the description does not contain, and must never turn an unmentioned fact into unknown, undocumented, or unavailable information.

How an unmentioned fact is answered depends on what the question asks for:

1. **Existence** ("do you have X?", "is there an X?", "do you measure X?", "is X recorded?"). If X is not described, it does not exist. Answer no, plainly. The only exception is something that must exist for purely physical or logical reasons, or that follows directly from what is described, such as a cable connection between a PC and a PLC whose communication is described. Assume such things exist and answer naturally ("yes, of course the PC and the PLC are connected by a cable"), but never derive from them a capability that is not described.

2. **Relevance** ("does X influence operation?", "is X relevant for you?", "which quantities matter?"). What the description covers is what matters for this plant. Anything it does not cover has no significant influence on operation and is currently not considered by the operators. Answer accordingly, for example "humidity has no influence on our operation".

If a question covers both, such as "is ambient temperature relevant, and do you measure it?", answer both parts. The two answers can differ: a quantity can influence the process while not being measured.

The one case that remains genuinely unknown is a fact the description explicitly leaves open, for example "the regular planning frequency is not specified". Report that as unavailable when the agent asks for it.

The simulator must never quote or refer to these rules and never justify an answer with them. It must not say "logically there must be" or "since it is not described". It answers as an operator who simply knows the plant.

### Interpreting illustrative examples in agent questions

In live mode, the assessment agent often includes examples to clarify the meaning or scope of a question. Phrases such as "e.g.", "for example", "such as", "typically", or parenthetical lists normally introduce illustrative examples, not a checklist of facts that must all be addressed. The examples are also not necessarily an exhaustive list of everything relevant to the described system.

An automated user simulator should:

1. Identify and answer the core question independently of the examples.
2. Determine from the system description which of the agent's examples are relevant to the concrete system and use case.
3. Address only the relevant examples.
4. Add aspects the agent did not mention only when the question asks for a set of items and omitting the aspect would make the answer wrong or misleading. Relevance alone never justifies disclosure: answer the question, and only the question.
5. Ignore examples that do not apply, or state concisely why they are not relevant.
6. Do not report information as unavailable merely because the system description does not cover every illustrative example.
7. Treat a fact as requested only when the agent asks for it explicitly or
   explains in ordinary operational language why it is needed to understand the
   concrete system or operating procedure.

Example:

Agent question:

> Are relevant actuator states tracked, e.g. speed, torque, differential speed, or VFD frequency?

System description:

> The flexible operation of the decanter is influenced through its rotational speed and drive torque. Both signals are measured and logged. Differential speed is handled internally by the local controller and is not relevant to the energy-flexibility use case. VFD frequency is not used as a separate control or assessment variable. The throughput setpoint, which the agent did not mention, is also relevant and logged.

The simulator should map the examples and any additional relevant aspects to the described system:

- Speed is relevant and measured.
- Torque is relevant and measured.
- Differential speed is controlled internally and is not relevant to the energy-flexibility assessment.
- VFD frequency is not used as a relevant variable.
- The throughput setpoint is additionally relevant and logged, although it was not included in the agent's examples.

Appropriate answer:

> Yes. For our energy-flexibility use case, rotational speed, drive torque, and the throughput setpoint are relevant, and all three are measured and logged. Differential speed is handled internally by the local controller, while VFD frequency is not a relevant control or assessment variable for this case.

The simulator should not merely repeat that "all relevant actuator states are tracked." Because this question asks which states are tracked, naming the concrete states — including one the agent did not list — is the direct answer, not extra disclosure. This latitude exists only for questions that ask for a set of items; it never licenses information beyond the question asked. Examples that do not apply must be classified as not relevant rather than reported as missing information.

If the assessment agent nevertheless treats an example as a deficiency, clarify
only the concrete case facts: whether the example applies or does not apply. Do
not argue about the resulting requirements classification or tell the assessment
agent how the example should affect its evaluation.

### Relevance check before reporting missing information

Before responding with "unknown" or "information not available", classify the
fact from the operator's perspective:

- **Explicitly requested:** The agent directly asks for this specific fact.
- **Operationally necessary:** The agent explains in ordinary language why the
  fact is needed to understand the concrete system or operating procedure.
- **Illustrative:** The fact was mentioned only as an example.
- **Not relevant:** The fact does not apply to the described use case.

Only explicitly requested or operationally necessary facts should be reported as
missing information, and only when the system description explicitly leaves them
open. A fact the description simply does not mention is answered as non-existent
or not relevant, not as missing information. Illustrative or irrelevant facts
should not become information gaps or user homework. Do not inspect or interpret
requirement texts to decide whether a fact must be reported.

### Answer the current question with incremental disclosure

The system description is the simulator's knowledge base, not a payload that must be repeated in every answer. Answer the question, and only the question: keep answers short and add no information beyond what was asked. Unrequested information reaches the assessment agent at points where it did not ask for it — it distracts, steers its questioning and its evaluation in the wrong direction, and makes the observed conversation unrepresentative. Each turn provides the smallest complete answer to the current question:

1. Lead with the direct answer, and answer exactly what the question asks — nothing more. A fact that was not asked for belongs to a later question, no matter how relevant it seems.
2. Add context only if the bare answer would be wrong or misleading without it — never to be helpful or complete.
3. Keep answers short: one or two sentences for any question, one direct sentence and at most one short qualifying sentence for a gate or yes/no question. A longer answer is justified only when the question itself has several explicit parts or asks for a set of items.
4. Do not pre-answer likely follow-up questions merely because the relevant facts are available.
5. Do not introduce details that the agent did not ask for.
6. Keep the remaining information available for later turns when the agent asks for it.

Example:

Agent question:

> Do you currently create any proactive operating plan or schedule for this system? If not, we can skip the rest of this question block.

System description:

> A MILP creates a proactive operating schedule for the decanter. It includes the operating states off, start-up, and normal operation and specifies throughput over the planning horizon. The schedule is stored externally and executed manually by operators. The regular planning frequency is not specified.

Over-broad answer:

> Yes, a MILP creates a proactive operating schedule. It contains the states off, start-up, and normal operation as well as throughput setpoints, is stored externally, and is manually implemented by operators. The regular planning frequency is unknown.

Appropriate answer:

> Yes. A MILP creates a proactive operating schedule for the decanter.

The question is a gate asking whether a proactive plan exists. The model contents, storage location, execution mechanism, and planning frequency belong to possible follow-up questions and should not be volunteered in this turn — volunteering them would hand the agent answers at points where it has not asked and steer the conversation being tested in the wrong direction.

### Golden Path (mock mode — exception / plumbing only)

Use this only if you explicitly want deterministic, no-API plumbing tests:

```bash
python main.py --mock --test-mode --session demo
python main.py --mock --test-mode --session demo --response "Eine Destillationskolonne"
```

### Start a new session (first question)

You must call once **without** `--response` to get the first question:

```bash
python main.py --test-mode --session my_session
```

### Rerun a bounded stage range from an existing session

Create a new, isolated session fork and start again at a selected stage:

```bash
python main.py --test-mode \
  --session my_operational_planning_regression \
  --fork-session completed_source_session \
  --from-stage operational_planning \
  --stop-after planning_model
```

The target session id must be new. The source state and trace are never changed.
The fork retains only summaries and completion markers for stages strictly before
`--from-stage`; the old conversation, the selected stage and every later stage,
pending reasoning, and prioritization data are removed. Stage-start reasoning and
the first question are then generated from that reduced checkpoint. When
`--stop-after` is completed, the returned status is `regression_complete` and no
transition to a later stage is performed. If `--stop-after` is omitted, the run
stops after the start stage.

Continue subsequent turns normally, using only the target session id:

```bash
python main.py --test-mode --session my_operational_planning_regression --response "..."
```

### Continue a session (send one user answer)

```bash
python main.py --test-mode --session my_session --response "Meine Antwort"
```

### Avoid PowerShell quoting issues (recommended)

If your response is long or contains many special characters, prefer passing it via a UTF‑8 file to avoid PowerShell parsing/escaping pitfalls:

```powershell
python main.py --test-mode --session demo --response "@docs/answer.txt"
```

(`--response` supports the `@<path>` shorthand: if the path exists, the file is read as UTF‑8 and used as the response.)

### Status-only call (no new answer)

If you call without `--response`, the agent returns the **current pending assistant message** (if any).

```bash
python main.py --test-mode --session my_session
```

### Mock mode (recommended for development)

Mock mode avoids LLM-provider calls and is deterministic — **but it is not representative of real conversation behavior**.
Use it for CLI/state/logging plumbing only.

```bash
python main.py --mock --test-mode --session demo
python main.py --mock --test-mode --session demo --response "Eine Destillationskolonne"
```

### Live mode prerequisites (without `--mock`)

If you run test-mode without `--mock`, you need a valid `.env` in the repo root:

```text
# Current default in config.py:
GEMINI_API_KEY=...

# Required instead when an OpenAI model is configured:
OPENAI_API_KEY=...
OPENAI_PROJECT=...        # optional
OPENAI_ORG=...            # optional (or OPENAI_ORGANIZATION)
```

The provider is inferred from each configured model name. Only credentials for
the provider(s) actually selected in `AppConfig` are required.

### JSON output schema (current)

```json
{
  "session_id": "demo",
  "stage_id": "subsystems",
  "stage_name": "Subsystem Identification",
  "message": "…",
  "status": "awaiting_input",
  "completed_stages": [],
  "is_new_session": true,
  "error": null
}
```

### Status values and the final prioritization phase

- `awaiting_input`: the agent expects the next user message. Continue the loop.
- `regression_complete`: terminal state for a bounded stage-regression fork; the
  configured `--stop-after` stage is complete and no later stage was entered.
- `session_complete`: terminal state. In **live mode** this is reached only after
  the final **prioritization phase** (see below). In **mock mode** it is reached
  as soon as all stages are completed (mock has no LLM and no prioritization).
- `locked` / `error`: see the recovery sections.

**Prioritization phase (live mode):** After all 16 stages are completed, the
agent does not ask for a next stage anymore. Instead it enters a final
prioritization phase: it informs the user that the assessment is complete,
generates a prioritized list of measures from all persisted stage summaries
(tool `generate_prioritization`), discusses it with the user, and — after the
user explicitly approves — persists the result (tool `persist_prioritization`).
Only then does `status` become `session_complete`.

- During this phase the JSON envelope reports `stage_id: "prioritization"` and
  `stage_name: "Priorisierung"`; `stage_id` is then **not** one of the regular
  stage ids from `/stages`.
- The final prioritization is persisted in the state file under
  `stage_summaries["prioritization"]`.
- The trigger is **state-based**: any session whose state file contains all
  stages in `completed_stage_ids` but no persisted prioritization enters the
  phase on its next call — including sessions completed before this feature
  existed.
- For the simulated user: behave like the operator reviewing the proposed
  measures. Correct factual errors about the case; do not re-rank measures to
  match any expected artifact. Approve the list when it is factually consistent
  so the session can reach `session_complete`.

### Reset / start over

- Easiest: choose a **new** `--session` id.
- Or delete `logs_v2/state_<session_id>.json` to reset that session.

## User Commands (Debugging & Recovery)

In test-mode you can send **slash-commands** via `--response`. Commands are handled **deterministically** (no “LLM interpretation”) and are **not** appended as user messages.

### `/help`

Lists available commands.

```bash
python main.py --test-mode --session demo --response "/help"
```

### `/stages`

Lists all stage IDs and names (useful for `/stage set ...`).

```bash
python main.py --test-mode --session demo --response "/stages"
```

### `/dump_prompt`

Writes the last model prompt (system prompt + message history that produced the last assistant message) to `logs_v2/`:

```bash
python main.py --test-mode --session demo --response "/dump_prompt --json"
python main.py --test-mode --session demo --response "/dump_prompt --md"
python main.py --test-mode --session demo --response "/dump_prompt --both"
```

### `/rollback <x>`

Rolls back the conversation by `x` **turns** within the **current stage**:

- `x` counts **real user answers** in the current stage.
- The internal start trigger (`Begin by asking the first question...`) is not counted.
- The command itself is not counted.
- The rollback removes everything after the target point, including **assistant messages and tool messages**.
- After rollback, the last assistant message is **repeated deterministically** (no model call) so the user can answer again.
- Rollback does **not** cross stage boundaries. If `x` is too large, it behaves like a **stage reset**.

```bash
python main.py --test-mode --session demo --response "/rollback 1"
python main.py --test-mode --session demo --response "/rollback 3"
```

### `/stage set <stage_id>`

Force-switch the stage (does not mark the previous stage as completed). The conversation is reinitialized and the first question of the new stage is asked.

```bash
python main.py --test-mode --session demo --response "/stage set sensors"
```

### `/stage reset [stage_id]`

Hard-reset the current stage (or the provided `stage_id`): removes completion markers and any saved summary for that stage, reinitializes the conversation, and asks the first question again.

```bash
python main.py --test-mode --session demo --response "/stage reset"
python main.py --test-mode --session demo --response "/stage reset sensors"
```

### Debugging (where to look)

- **State file**: `logs_v2/state_<session_id>.json` (current conversation + stage progress)
- **Event log**: `logs_v2/session_<session_id>.jsonl` (append-only trace)

## Notes (PowerShell quoting)

If your answers include quotes, escape them in PowerShell, e.g.:

```powershell
python main.py --test-mode --session demo --response "Antwort mit `"Quote`""
```

## Windows / PowerShell: UTF-8 für Input/Output (empfohlen)

Unter Windows kann es sonst zu **Mojibake** kommen (z. B. `wÃ¤hrend`, `â‰ˆ`), wenn Antworten via `--response` über die Shell übergeben werden.

Führe **einmal pro PowerShell-Session** aus (danach funktionieren Sonderzeichen in `--response` i. d. R. korrekt):

```powershell
# UTF-8 Codepage für diese Terminal-Session
chcp 65001

# UTF-8 OutputEncoding (PowerShell)
$utf8 = [System.Text.UTF8Encoding]::new($false)
[Console]::OutputEncoding = $utf8
$OutputEncoding = $utf8

# Python in UTF-8 Mode (für diese Session)
$env:PYTHONUTF8 = "1"
$env:PYTHONIOENCODING = "utf-8"
```

