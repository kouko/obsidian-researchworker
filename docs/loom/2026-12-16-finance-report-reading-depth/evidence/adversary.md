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
