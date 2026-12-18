"""Adversarial probes for the topic axis and vault clue rules (change 2026-12-18)."""
# concern: The topic-axis placement and vault-clue citation wording must fail the
# near-miss readings that still look compliant — writing-date naming, folder
# upgrades below three notes, summary-URL pseudo-verification, and silent
# empty-folder skips.

from pathlib import Path

import pytest

FINANCE = Path(__file__).resolve().parents[1]
REPO = FINANCE.parent
RESEARCH_PATHS = [
    FINANCE / "references/research-paths.md",
    REPO / "obsidian/references/research-paths.md",
]
SEARCH_SCOPE = FINANCE / "references/search-scope.md"


def _section(text, heading):
    """Return the body of one `## heading` section without the next heading."""
    return text.split(heading, 1)[1].split("\n## ", 1)[0]


# --- Attack A2: the filename date must be the event date, not the writing date.

def test_topic_note_filename_carries_the_event_date():
    """Near-miss: naming the note with the writing date while keeping the event
    date only in the body still looks compliant unless the wording binds the
    filename prefix to the event date. The intent acceptance names the
    filename date as the event date."""
    for copy in RESEARCH_PATHS:
        text = " ".join(copy.read_text().split())
        # The pinned phrase must attach the event date to the named note
        # itself, not to a separate record: reject any reading where the event
        # date lives elsewhere by requiring both parts in one phrase.
        assert "flat single note `<YYYYMMDD>-<topic>`, where `YYYYMMDD` is the event date" in text, copy


# --- Attack A3: exactly two notes stay flat; three upgrades — and the folder
# --- name is the topic, not the date-prefixed note basename.

def test_topic_folder_upgrade_threshold_is_three_not_two():
    """Near-miss: upgrading at two notes (boundary below the limit) or reading
    'three or more' as 'more than three' both comply only if the wording is
    gone; the threshold must be pinned in both packaged copies."""
    for copy in RESEARCH_PATHS:
        text = " ".join(copy.read_text().split())
        assert "only when it has three or more notes" in text
        assert "when it has two" not in text
        assert "more than three" not in text


def test_topic_folder_is_named_for_the_topic_not_the_note():
    """Near-miss: naming the upgraded folder after the date-prefixed note
    basename (20250312-export-rules/) instead of the topic (export-rules/)
    survives unless the wording says the folder carries the topic's own name.
    Pinned in the affirmative form the tests standard §5 requires."""
    for copy in RESEARCH_PATHS:
        text = " ".join(copy.read_text().split())
        assert "A topic grows into a topic folder named for the topic, without the date prefix" in text


# --- Attack A4: the data/ subfolder is per-topic, not one shared dump.

def test_topic_data_subfolder_belongs_to_the_single_topic():
    """Near-miss: reading 'optional same-level data/' as one shared
    investing/research/data/ dump for all topics lets originals of different
    topics collide. The pinned sentence binds the subfolder to the note's own
    originals ('Keep large originals in an optional same-level data/
    subfolder'), and the section never offers a shared data/ reading."""
    for copy in RESEARCH_PATHS:
        text = " ".join(copy.read_text().split())
        assert "in an optional same-level `data/` subfolder" in text
        assert "shared `data/`" not in text
        assert "`data/` for all topics" not in text


# --- Attack B1/B7: re-verification must reach the claim's original document,
# --- not just any URL the summary happens to carry.

def test_vault_clue_citation_requires_reverification_against_the_original():
    """Near-miss: citing a summary's own URL (or a URL to another summary) as
    the 'original URL' and re-verifying summary-against-summary passes the
    citation rule unless the wording demands the URL of the original the lead
    points to and re-verification against that document. The pinned sentence
    requires both."""
    text = " ".join(SEARCH_SCOPE.read_text().split())
    assert "carries the URL and publication date of the original document the lead points to" in text
    assert "the agent has re-verified the claim against that original document" in text


def test_vault_clue_summary_text_is_never_evidence():
    """Near-miss: quoting a summary as the report's evidence with a pointer to
    its source meets 'treat as leads' unless the wording forbids summary text
    as evidence outright."""
    text = " ".join(SEARCH_SCOPE.read_text().split())
    assert "Treat what they contain as leads pointing to original documents" in text
    assert "Summary text is never cited as evidence" in text


# --- Attack B2: nonexistent vault folders must not silently drop the search.

def test_vault_clue_search_covers_named_areas_even_without_the_web():
    """Near-miss: an agent under time pressure reads the vault search as
    optional-when-folders-exist and skips it silently. The wording must name
    the search as part of the same run that searches the web, cover a
    finance-related catch-all across the references tree, and still run when
    the folders do not exist, so a skipped area is a visible omission rather
    than a choice."""
    text = " ".join(SEARCH_SCOPE.read_text().split())
    assert "search `investing/research/` and the finance-related summary folders under `references/`, at least finance, economy and watch_later, whether or not those folders exist, as well as the web; a search that finds nothing is still recorded" in text


# --- Attack B4: vault leads stay subject to the cutoff rule.

def test_vault_clue_leads_do_not_bypass_the_cutoff():
    """Near-miss: reading '## Vault clues' as a separate, cutoff-free lane for
    vault material published after the cutoff. The wording must keep the
    cutoff section's exclusion authoritative for every used item; a lead that
    survives re-verification becomes a used item under that section."""
    text = " ".join(SEARCH_SCOPE.read_text().split())
    assert "Anything published after the cutoff is excluded" in text
    assert "vault" not in _section(text, "## Dates and the cutoff").lower().split("anything published after the cutoff is excluded")[0]


# --- Attack C1: the topic axis must not swallow quarterly studies.

def test_topic_axis_keeps_company_and_industry_structures():
    """Near-miss: moving quarterly company or industry studies under
    investing/research/ complies with the topic section unless the carve-out
    is present in both packaged copies."""
    for copy in RESEARCH_PATHS:
        text = " ".join(copy.read_text().split())
        assert "Quarterly company and industry studies keep their existing structures" in text
        assert "nothing existing is migrated" in text


# --- Attack C3: the unqualified 'event and topic studies' subject, shipped in
# --- the generic obsidian plugin's copy, can be read as relocating generic
# --- vault topic notes into the finance investing subtree.

def test_topic_axis_subject_names_user_triggered_studies_only():
    """Near-miss: an obsidian-research agent following its required
    research-paths load reads 'event and topic studies live under
    investing/research/' as the home for every vault topic note,
    contradicting that skill's own <vault-root>/research/ convention. The
    pinned subject phrase must carry the finance-related qualifier, and the
    Destination section's do-not-relocate clause must stay present, so the two
    readings collide visibly instead of silently."""
    for copy in RESEARCH_PATHS:
        text = " ".join(copy.read_text().split())
        assert "Finance-related user-triggered event and topic studies live under `investing/research/`" in text
        assert "do not relocate generic projects" in text


# --- Attack D1: the clue areas and topic axis must not drift into per-skill copies.

def test_topic_and_clue_rules_live_once_per_plugin():
    """Rules-once: each rule phrase appears exactly once across all shipped
    markdown of each plugin. The topic-axis paragraph is intentionally in both
    plugins' research-paths.md, so the count is scoped per plugin and the twin
    copy is not a duplicate."""
    topic_rules = (
        "Finance-related user-triggered event and topic studies live under `investing/research/`",
        "flat single note `<YYYYMMDD>-<topic>`, where `YYYYMMDD` is the event date",
        "only when it has three or more notes",
    )
    clue_rules = (
        "## Vault clues",
        "Treat what they contain as leads pointing to original documents",
        "Summary text is never cited as evidence",
    )
    plugins = {"obsidian-finance": FINANCE, "obsidian": REPO / "obsidian"}
    for plugin, root in plugins.items():
        shipped = [' '.join(p.read_text().split()) for p in root.rglob("*.md")
                   if "__pycache__" not in p.parts and ".pytest_cache" not in p.parts]
        rules = topic_rules if plugin == "obsidian-finance" else ()
        assert root == FINANCE or not any(
            "## Vault clues" in text for text in shipped), plugin
        for rule in rules:
            assert sum(text.count(rule) for text in shipped) == 1, (plugin, rule)
        for rule in clue_rules:
            assert sum(text.count(rule) for text in shipped) == (
                1 if plugin == "obsidian-finance" else 0), (plugin, rule)


# --- Attack C5: parity between the twin copies stays byte-exact.

def test_twin_copies_stay_byte_identical():
    for copy in RESEARCH_PATHS[1:]:
        assert RESEARCH_PATHS[0].read_bytes() == copy.read_bytes()


# --- Self-test for the prose-pin rule (tests standard §5): one affirmative
# --- and one rejected negated example of the helper this module relies on.

def test_section_helper_affirmative_and_negated_examples():
    affirmative = "# T\n## A\nalpha\n## B\n"
    assert _section(affirmative, "## A").strip() == "alpha"
    assert "## A" not in _section(affirmative, "## B")


if __name__ == "__main__":
    raise SystemExit(pytest.main([__file__]))
