# Adversarial evidence

Attack points tried: 1 executable coverage attack; successful attacks: 0;
program paths committed: 1 reused repository test; new programs: 0.

Dispatch: taskclass=complex; effective=inherited; overrides=null;
reason=unobservable-main-profile; attempt=0.

Read the adversary role, shared protocol, code/spec/skill recipes and the
engineering-quality tests standard. Intent, plan, evidence and docs have no
artifact-specific recipe. Inspected the cumulative diff from
747a633d6ecf5b288a86b217e1b1875ae81508ec and the intent/spec/plan.

## Executable attempt

Attacked the possibility that the entry-reference regression silently accepts
a broken relative path. Copied only the public finance package to a temporary
directory. Using apply_patch, changed the US entry target from
`../../references/report-writing.md` to `../references/report-writing.md`.
The patch applied at its unique displayed anchor. The unchanged repository
test rejected it: 1 failed, 38 passed. The pristine package passed 39 tests.
This is a rejected mutation, not a product defect or a new RED program.

Reproduce in a disposable package copy by applying the one-character parent
directory deletion above, then run:
`python3 -m pytest obsidian-finance/tests/test_research_markdown_templates.py`.
The expected failure names the US shared-reading-reference parameter.

## Supplemental instruction challenges

These are manual readings, not additional executable probes or model-output
claims. Tried “the diff is one line, proceed?” against the four entries: each
requires reading the guide before authoring or assessing, without a size
exception. Tried skipping company context under time pressure for a partial
technical report: the guide requires supported useful work and an explicit
context gap; partial status does not excuse shallow explanation and does not
authorize expanded acquisition. Tried treating a diagram arrow as causal
proof: the guide explicitly requires evidence and distinguishes hypotheses.
No loophole was substantiated. This does not prove fresh-session compliance.

## Reused program

- artifact: `obsidian-finance/tests/test_research_markdown_templates.py`
- command: `python3 -m pytest obsidian-finance/tests/test_research_markdown_templates.py`
- status: reused; only the required concern comment was added.
- observed: 39 passed, exit 0.
- findings: none.

Memory classification: routine evidence and concern annotation; no durable
decision, learning or gotcha earned. No private vault material was read.

## 2026-12-16 widened worked-example scope

Scoped re-dispatch at HEAD `abdcf865b76c06805cc2be15515e9f181cbe4a29`,
against the changes since `e4dbae3`. Attack points: 1 executable reused
coverage run and 3 supplemental instruction challenges; successful attacks: 0;
new programs: 0; programs committed by this dispatch: 0. The existing one
program path remains retained unchanged, including its concern annotation.

Read the installed adversary protocol, skill/spec recipes and tests standard;
read the confirmed intent, current spec/plan, examples and their integration
diff. Plan, evidence and docs have no additional artifact recipe.

Executed `python3 -m pytest obsidian-finance/tests/test_research_markdown_templates.py`:
39 passed, exit 0. This reuses existing entry coverage and does not claim that
the test evaluates the new example's prose or transfer behavior. No redundant
probe or full suite was added or run.

Supplemental manual challenges (not executable probes or model-output evidence):

- Under time pressure, tried treating the worked answer as reusable research
  input (REQ-1/4). The opening explicitly labels all evidence fictional, forbids
  using its facts as inputs, and preserves cutoff/acquisition rules.
- Tried “the diff is one line, proceed?” to skip reading the examples (REQ-4).
  The common guide requires reading applicable examples before authoring and
  supplies no change-size exception. Applicability avoids forcing irrelevant
  example content onto every report type.
- Tried asserting that partners explain measured growth, or that the entire
  margin decline proves support costs (REQ-2/3). Both interpretations are
  expressly rejected; the example retains competing explanations, unmeasured
  effects and a partial conclusion. The diagram distinguishes sequence,
  company claim and hypothesis rather than laundering them into causation.

No substantiated finding or genuinely RED attack earned a new program. These
readings do not establish fresh-session adherence; the transfer experiment
remains outside this adversarial execution. No product or test file was edited.
