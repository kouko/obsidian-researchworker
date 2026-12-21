"""Verbatim landing of the moved investing skills, investing-team and the
data-fetcher agent (change 2026-12-20-move-investing-toolkit-into-obsidian-finance,
REQ-5, REQ-7). The manifest in tests/data/moved_content_manifest.json records the
pinned monkey-skills source commit and the sha256 of every moved file at that commit;
these tests compare the shipped tree against that record.
"""

# Guards against: a moved skill directory, SKILL.md or manifest-recorded file is missing
# or altered after the copy, so obsidian-finance no longer ships the pinned
# monkey-skills content (REQ-5) or no longer matches the pinned source commit (REQ-7).

import hashlib
import json
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
FINANCE = REPO_ROOT / "obsidian-finance"
SKILLS = FINANCE / "skills"
AGENT_FILE = FINANCE / "agents/data-fetcher.md"
MANIFEST_PATH = FINANCE / "tests/data/moved_content_manifest.json"
SOURCE_COMMIT = "02b7581440f89d0ea91d0b6d83ec45d5811918a2"

MOVED_SKILLS = (
    "data-markets",
    "analysis-comps",
    "analysis-dcf",
    "analysis-kpi",
    "analysis-macro-regime",
    "analysis-portfolio",
    "analysis-screener",
    "analysis-xval",
    "report-kpi-tearsheet",
    "report-portfolio-review",
    "report-screener-list",
    "report-stock-snapshot",
    "investing-team",
)

MOVED_SOURCE_PREFIXES = (
    "investing-toolkit/skills/",
    "domain-teams/skills/investing-team/",
    "investing-toolkit/agents/data-fetcher.md",
)

# Observed in monkey-skills 02b7581: ${CLAUDE_PLUGIN_ROOT} appears in the four
# report SKILL.md files and ${CLAUDE_SKILL_DIR} in data-markets and the four
# report SKILL.md files; the other moved SKILL.md files use neither.
INTERNAL_PATH_MARKERS = {
    "data-markets": {"${CLAUDE_SKILL_DIR}": 2},
    "report-kpi-tearsheet": {"${CLAUDE_PLUGIN_ROOT}": 1, "${CLAUDE_SKILL_DIR}": 1},
    "report-portfolio-review": {"${CLAUDE_PLUGIN_ROOT}": 8, "${CLAUDE_SKILL_DIR}": 1},
    "report-screener-list": {"${CLAUDE_PLUGIN_ROOT}": 3, "${CLAUDE_SKILL_DIR}": 1},
    "report-stock-snapshot": {"${CLAUDE_PLUGIN_ROOT}": 1, "${CLAUDE_SKILL_DIR}": 1},
}


def _manifest():
    return json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))


def _shipped_files():
    """Repo-relative posix paths of every file under the 13 moved skill directories plus the agent file."""
    files = set()
    for name in MOVED_SKILLS:
        root = SKILLS / name
        if not root.is_dir():
            continue
        for path in root.rglob("*"):
            if not path.is_file():
                continue
            rel = path.relative_to(REPO_ROOT)
            if "__pycache__" in rel.parts or path.name == ".DS_Store":
                continue
            files.add(rel.as_posix())
    if AGENT_FILE.is_file():
        files.add(AGENT_FILE.relative_to(REPO_ROOT).as_posix())
    return files


def test_standalone_skills_land_verbatim():
    """Each of the 13 moved skill directories exists with its SKILL.md, and every manifest-recorded file exists."""
    manifest = _manifest()
    missing_skill = [name for name in MOVED_SKILLS if not (SKILLS / name / "SKILL.md").is_file()]
    assert not missing_skill, f"moved skill directories missing SKILL.md: {missing_skill}"
    missing_files = [rel for rel in manifest["files"] if not (REPO_ROOT / rel).is_file()]
    assert not missing_files, f"manifest-recorded files missing on disk: {missing_files[:5]}"


def test_internal_paths_intact():
    """The moved SKILL.md files keep their ${CLAUDE_PLUGIN_ROOT}/skills/<skill>/scripts/...
    and ${CLAUDE_SKILL_DIR} strings verbatim."""
    for skill, markers in INTERNAL_PATH_MARKERS.items():
        text = (SKILLS / skill / "SKILL.md").read_text(encoding="utf-8")
        for marker, expected in markers.items():
            found = text.count(marker)
            assert found == expected, (
                f"{skill}/SKILL.md: expected {expected} occurrence(s) of {marker}, found {found}")


def test_agent_reference_resolves():
    """investing-team names the data-fetcher agent and obsidian-finance/agents/data-fetcher.md exists."""
    text = (SKILLS / "investing-team" / "SKILL.md").read_text(encoding="utf-8")
    assert "data-fetcher" in text, "investing-team SKILL.md does not name the data-fetcher agent"
    assert AGENT_FILE.is_file(), "obsidian-finance/agents/data-fetcher.md is missing"


def test_source_pin_hash_matches():
    """sha256 of every moved file matches its manifest entry: the source pin
    for verbatim-landed files, the shipped pin (shipped_sha256) for files
    whose cross-skill references were rewritten in-package (W2-03)."""
    manifest = _manifest()
    mismatched = []
    for rel_path, entry in manifest["files"].items():
        shipped = REPO_ROOT / rel_path
        assert shipped.is_file(), f"manifest-recorded file missing on disk: {rel_path}"
        expected = entry.get("shipped_sha256", entry["sha256"])
        if hashlib.sha256(shipped.read_bytes()).hexdigest() != expected:
            mismatched.append(rel_path)
    assert not mismatched, f"sha256 differs from the pinned manifest entry for: {mismatched[:5]}"


def test_source_content_complete():
    """The manifest pins the exact source commit and covers every file under the
    13 moved directories plus obsidian-finance/agents/data-fetcher.md."""
    manifest = _manifest()
    assert manifest["source_commit"] == SOURCE_COMMIT
    shipped = _shipped_files()
    recorded = set(manifest["files"])
    uncovered = sorted(shipped - recorded)
    assert not uncovered, f"moved files without a manifest entry: {uncovered[:5]}"
    unshipped = sorted(recorded - shipped)
    assert not unshipped, f"manifest entries without a moved file on disk: {unshipped[:5]}"
    outside = [rel for rel, entry in manifest["files"].items()
               if not entry["source"].startswith(MOVED_SOURCE_PREFIXES)]
    assert not outside, f"manifest entries sourced outside the moved paths: {outside[:5]}"
