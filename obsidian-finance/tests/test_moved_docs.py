"""Verbatim landing of the investing-toolkit docs and the provenance record
for the moved content (change 2026-12-20-move-investing-toolkit-into-obsidian-finance,
REQ-5, REQ-7). Moving the docs under obsidian-finance/docs/ makes the moved
skills' ../../docs/ links resolve inside the package, and PROVENANCE.md records
where the moved content came from.
"""

# Guards against: a moved docs file is missing or altered, a relative link inside the
# moved docs or a ../../docs/ link in the moved skills dangles, historical prose
# citations were rewritten instead of kept verbatim, or PROVENANCE.md lost the
# moved-content origin record.

import hashlib
import re
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
FINANCE = REPO_ROOT / "obsidian-finance"
DOCS = FINANCE / "docs"
SKILLS = FINANCE / "skills"
PROVENANCE = FINANCE / "PROVENANCE.md"
SOURCE_COMMIT = "02b7581440f89d0ea91d0b6d83ec45d5811918a2"

# sha256 of each blob at monkey-skills commit 02b7581, as produced by
# `git -C <monkey-skills> cat-file blob 02b7581:investing-toolkit/docs/<rel>`.
# Docs whose cross-skill references were rewritten in-package (W2-03) carry
# their post-rewrite sha under EXPECTED_DOCS_SHIPPED_SHA256 instead; the
# source pin below stays as the origin record.
EXPECTED_DOCS_SHA256 = {
    "adr/0001-data-analysis-report-layers.md":
        "e15375eb70de927759421ad77c5f01e557215a0ac074b69874313a4413c6583f",
    "adr/0002-layer-1-staging-tier-normalization.md":
        "db71fe4c86980dd8ef4df842bb3959c219ee6e86d9f5deaa07d990d2659139fe",
    "adr/0003-t3-financial-statement-normalization.md":
        "1015d6e9a45a32b04aea4c45a0dd2a93f4cf7386e43381d55f91d291fa3dc83e",
    "adr/0004-analysis-macro-regime-phase1-per-country-classifiers.md":
        "b1e0f253e31f655c950ea903633f9fd3b07b6760a691de5d2ad18ab7f9cb4398",
    "adr/0007-skill-self-contained-cache-helpers.md":
        "a65ca2f48bfa993f6ae88fc47ece45e68cb33a074b7949f0d06a719aa6e8240b",
    "adr/0008-remove-mcp-server.md":
        "79d6be8da666562066857c30f20d51e64638d91c87ca86ef0716771dd2ab686c",
    "adr/0009-data-markets-consolidation-and-cache-util.md":
        "e3cfb08fc0897cf9224a7328082342dcc967b90f8f70e13cb9738958a0cb0407",
    "cache-policy.md":
        "b55c8f16a7c554c0e04ef91acd6c42a3e2d3bba83618f191ba2904ab29d7f68f",
    "design-principles.md":
        "8c012e4ec1bdd577c717b8ffbf1c412ca81fce3db620aa0936eb0531fbaf144f",
    "industry-indicator-cadence.md":
        "4d80bdfc181909d7f65f71a8a541aa44ca6150f6c8080c9da2c37b8c19147441",
    "migration-v2.0.0.md":
        "e178100d0b1dbcd69fb0040b5e97698d47a14655631ab97d33a87ead25e57945",
    "normalization-contract.md":
        "7c470e5af92adb12727939dc4ffd057f4aff8abe8541cf8eda1d814faef28a5d",
}

# Post-W2-03 shipped sha256 for docs edited in-package (source pin above is
# the unchanged origin record).
EXPECTED_DOCS_SHIPPED_SHA256 = {
    "adr/0001-data-analysis-report-layers.md":
        "0fe61168ecede70ab7155d86e845852a587058d9c69b2b98e5ea802b8abb3ef4",
    "design-principles.md":
        "f82f7c9f83cf4453aaaef8971113359b5b149f748e50ffbd2401566c7045cc1b",
    "industry-indicator-cadence.md":
        "b965d2637f487ee5d5d069511349095118590ae05812a7832843ffd8ebbd2bbb",
}

# Links in the moved docs whose normalized target lies outside
# obsidian-finance/docs/ are excluded from the inside-package resolve assertion
# and kept verbatim rather than repaired:
# - ../CHANGELOG.md: CHANGELOG.md is not moved by design (spec Design decision).
# - ../../docs/superpowers/...: historical citations outside the plugin by design.
# - ../../tests/... and ../tests/...: land only when the test suite moves (W3-01).
# - ../skills/using-investing-toolkit/SKILL.md: cross-skill reference rewritten
#   in W2-03 once the router lands as using-obsidian-finance.

INLINE_LINK = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)")
REFERENCE_LINK = re.compile(r"^\s*\[[^\]]+\]:\s*(\S+)", re.M)


def _relative_links(md_file):
    text = md_file.read_text(encoding="utf-8")
    for target in INLINE_LINK.findall(text) + REFERENCE_LINK.findall(text):
        if "://" in target or target.startswith(("#", "mailto:")):
            continue
        path = target.split("#", 1)[0]
        if path:
            yield path


def _inside(path, root):
    try:
        path.relative_to(root)
    except ValueError:
        return False
    return True


def test_docs_tree_complete_and_verbatim():
    """Each of the 12 source docs exists under obsidian-finance/docs/ with the
    sha256 recorded for the pinned monkey-skills commit (or, for docs whose
    cross-skill references were rewritten in W2-03, the recorded shipped sha)."""
    mismatched = []
    for rel, expected in EXPECTED_DOCS_SHA256.items():
        shipped = DOCS / rel
        if not shipped.is_file():
            mismatched.append(f"{rel}: missing")
            continue
        actual = hashlib.sha256(shipped.read_bytes()).hexdigest()
        expected_sha = EXPECTED_DOCS_SHIPPED_SHA256.get(rel, expected)
        if actual != expected_sha:
            mismatched.append(f"{rel}: sha256 differs")
    assert not mismatched, f"moved docs differ from the pinned manifest entry: {mismatched}"


def test_docs_relative_links_resolve():
    """Relative links inside the moved docs resolve when their target stays
    under obsidian-finance/docs/, and every ../../docs/ link in the moved skills
    resolves to an existing file under obsidian-finance/docs/."""
    docs_root = DOCS.resolve()
    unresolved = []
    for md_file in sorted(DOCS.rglob("*.md")):
        for target in _relative_links(md_file):
            resolved = (md_file.parent / target).resolve()
            if not _inside(resolved, docs_root):
                continue
            if not resolved.exists():
                unresolved.append(f"{md_file.relative_to(REPO_ROOT)} -> {target}")
    assert not unresolved, f"docs-relative links do not resolve: {unresolved}"

    skill_links = []
    for md_file in sorted(SKILLS.rglob("*.md")):
        for target in _relative_links(md_file):
            if not target.startswith("../../docs/"):
                continue
            resolved = (md_file.parent / target).resolve()
            skill_links.append((md_file, target, resolved))
    assert skill_links, "no ../../docs/ links found in obsidian-finance/skills/**/*.md"
    dangling = [
        f"{md_file.relative_to(REPO_ROOT)} -> {target}"
        for md_file, target, resolved in skill_links
        if not resolved.is_file() or not _inside(resolved, docs_root)
    ]
    assert not dangling, f"../../docs/ links in skills do not resolve: {dangling}"


def test_historical_citations_verbatim():
    """Historical citations to monkey-skills repository records and the moved
    docs' already-dead links stay verbatim in the moved copies."""
    citations = {
        "skills/data-markets/SKILL.md": ("docs/loom/backlog/",),
        "skills/analysis-kpi/SKILL.md": (
            "docs/loom/2026-07-12-us-sec-primary-source-layer/specs/operational-kpi/spec.md",
        ),
        "skills/analysis-comps/SKILL.md": ("docs/superpowers/specs/",),
        "skills/analysis-comps/references/divergence-thresholds.md": ("docs/superpowers/specs/",),
        "skills/report-stock-snapshot/SKILL.md": (
            "docs/superpowers/specs/2026-05-01-investing-toolkit-v2.0.0-three-layer-design.md",
        ),
        "skills/report-kpi-tearsheet/SKILL.md": ("docs/loom/specs/2026-07-23-kpi-tearsheet.md",),
        "docs/migration-v2.0.0.md": (
            "](../../docs/superpowers/specs/2026-05-01-investing-toolkit-",
            "](../CHANGELOG.md)",
        ),
    }
    missing = []
    for rel, needles in citations.items():
        path = FINANCE / rel
        text = path.read_text(encoding="utf-8") if path.is_file() else ""
        for needle in needles:
            if needle not in text:
                missing.append(f"{rel}: {needle}")
    assert not missing, f"historical citations no longer verbatim: {missing}"


def test_provenance_records_move():
    """PROVENANCE.md records the moved content's origin and keeps the existing
    SEC section."""
    text = PROVENANCE.read_text(encoding="utf-8")
    required = (
        SOURCE_COMMIT,
        "2.41.0",
        "5.11.2",
        "investing-team",
        "MIT",
        "c66424d387584c8ddb8c9dd109d15bfbd08b6802",
    )
    missing = [literal for literal in required if literal not in text]
    assert not missing, f"PROVENANCE.md is missing: {missing}"
