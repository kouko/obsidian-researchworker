"""Exercises bundled note templates and Obsidian property contracts."""
# concern: Broken shared reading-standard links can bypass finance authoring guidance.

from pathlib import Path
import re
from string import Template

import pytest

from test_research_store import CUTOFF, load


ROLES = {
    "research-overview": (),
    "asset-entry": ("asset_id",),
    "quarter-navigation": ("asset_id", "fiscal_quarter"),
    "review": ("asset_id", "fiscal_quarter", "as_of", "review_id", "status"),
    "source-registration": ("asset_id", "source_id", "source_version"),
    "method-registration": ("asset_id", "method_id", "method_version"),
    **{role: ("asset_id", "fiscal_quarter", "as_of", "review_id", "status")
       for role in ("financial-analysis", "operating-analysis", "industry-and-competition",
                    "forward-forecast", "valuation-and-risk", "technical-analysis", "synthesis")},
}
TEMPLATES = Path(__file__).parents[1] / "skills/us-equity-research/templates"


@pytest.mark.parametrize("skill", ["us-equity-research", "tw-equity-research",
                                   "industry-research", "technical-analysis"])
def test_finance_skill_shared_reading_reference_resolves(skill):
    entry = TEMPLATES.parents[1] / skill / "SKILL.md"
    targets = re.findall(r"\]\(([^)]+report-writing\.md)\)", entry.read_text())
    assert len(targets) == 1
    assert (entry.parent / targets[0]).resolve().is_file()


SEARCH_SCOPE = TEMPLATES.parents[2] / "references/search-scope.md"


@pytest.mark.parametrize("skill", ["us-equity-research", "tw-equity-research",
                                   "industry-research"])
def test_research_skill_requires_search_scope_reference(skill):
    entry = TEMPLATES.parents[1] / skill / "SKILL.md"
    targets = re.findall(r"\]\(([^)]+search-scope\.md)\)", entry.read_text())
    assert len(targets) == 1
    assert (entry.parent / targets[0]).resolve() == SEARCH_SCOPE.resolve()


def test_search_scope_rules_live_once_in_reference():
    rules = ("earnings-call content", "analyst expectations", "peer or competitor",
             "upstream and downstream supply-chain", "news and policy events",
             "published after the cutoff is excluded",
             "Never write a gap without a search record",
             "overlaps the issuer's fiscal quarter most",
             "A user-named industry quarter takes precedence")
    reference = SEARCH_SCOPE.read_text()
    shipped = [p.read_text() for p in SEARCH_SCOPE.parents[1].rglob("*.md")]
    for rule in rules:
        assert reference.count(rule) == 1
        assert sum(text.count(rule) for text in shipped) == 1
    for retired in ("Continue independently supported work when call material is unavailable",
                    "narrow the conclusion and leave required work pending"):
        assert not any(retired in text for text in shipped)


def test_search_scope_vault_clue_rules_live_once_in_reference():
    rules = ("## Vault clues",
             "search `investing/research/` and the finance-related summary folders "
             "under `references/`, at least finance, economy and watch_later",
             "whether or not those folders exist",
             "a search that finds nothing is still recorded",
             "Treat what they contain as leads pointing to original documents",
             "not as evidence",
             "carries the URL and publication date of the original document the lead points to",
             "the agent has re-verified the claim against that original document",
             "Summary text is never cited as evidence")
    reference = ' '.join(SEARCH_SCOPE.read_text().split())
    shipped = [' '.join(p.read_text().split()) for p in SEARCH_SCOPE.parents[1].rglob("*.md")]
    for rule in rules:
        assert reference.count(rule) == 1
        assert sum(text.count(rule) for text in shipped) == 1


def test_search_scope_gap_source_rules_live_once_in_reference():
    """Rules-once: each gap-discipline phrase from the amended search-scope.md
    appears exactly once across all shipped markdown of obsidian-finance."""
    rules = (
        "## Data sources",
        "Before declaring a gap for a data type this table lists",
        "the search must have consulted that type's listed primary source",
        "A gap row for a listed type without consulting its listed source does not meet the standard",
        "A schedule cell carries the source's own published rule",
        "A row that names only the missing fact and where to look next, without naming the sources or queries actually searched, is not a gap row",
        "blocked is not the same as missing",
        "re-read every gap row once",
        "gets one added by searching, not by editing the row",
        "the pass runs once per report",
        "prefer fetching the primary source directly over relying on search results",
        "Use dated archive snapshots (such as web.archive.org captures) to establish what was available by the cutoff",
        "Never take a number from a search-engine AI summary",
        "**Japan stocks:**",
        "TDnet, operated by the Tokyo Stock Exchange",
        "disclosed when the issuer files; no fixed legal time",
        "within 3 months after fiscal year end for domestic issuers (Financial Instruments and Exchange Act art. 24)",
        "within 5 days excluding Sundays and specified holidays",
        "FIA, the known aggregator for Japan short-interest data",
        "verify the source's own rule",
        "weekly; posted the 4th business day after the data week (usually Thursday)",
        "disclosed upon each acquisition; no fixed schedule",
        "earnings-call transcripts",
        "the issuer's investor-relations page and SEC 8-K exhibits",
        "event-driven; published around the earnings call, no fixed schedule",
        "corporate-bond trade data",
        "FINRA TRACE (the Trade Reporting and Compliance Engine)",
        "reported as soon as practicable under FINRA Rule 6730; some categories carry delays, verify the rule's own wording",
        "government contract awards",
        "USAspending.gov",
        "contract data refreshed daily; financial-assistance data monthly",
        "options-sentiment indices",
        "CBOE (VIX index and put/call ratio data)",
        "published daily after market close",
    )
    reference = ' '.join(SEARCH_SCOPE.read_text().split())
    shipped = [' '.join(p.read_text().split()) for p in SEARCH_SCOPE.parents[1].rglob("*.md")]
    for rule in rules:
        assert reference.count(rule) == 1
        assert sum(text.count(rule) for text in shipped) == 1


def test_equity_skill_uses_fixed_quarter_publication_and_recovery():
    skill = (TEMPLATES.parent / "SKILL.md").read_text()
    assert skill.count('storage="quarterly"') == 2
    assert "run-directory/review.md" not in skill
    assert "recover_quarterly(root, asset_id, quarter)" in skill
    assert "2024Q3 AAPL Apple - 00 Research Overview.md" in skill


VALUES = {
    "title_yaml": '"Apple Research"',
    "asset_id_yaml": '"aapl"',
    "issuer_yaml": '"AAPL"',
    "question_id_yaml": '"finance"',
    "required_sources_yaml": '["filing-{fiscal}"]',
    "depends_on_yaml": "[]",
    "fiscal_quarter_yaml": '"2024Q2"',
    "as_of_yaml": f'"{CUTOFF}"',
    "review_id_yaml": '"q2-a"',
    "status_yaml": '"partial"',
    "source_id_yaml": '"filing-q2"',
    "source_version_yaml": '"q2-v1"',
    "method_id_yaml": '"comparison"',
    "method_version_yaml": '"comparison-v1"',
    "source_record": "version: 1",
    "method_record": "version: 1",
    "overview_record": "version: 1",
    "available_at_properties": "",
}


class SampleValues(dict):
    def __missing__(self, key):
        return "Sample content"


def _render(role, codec):
    if role == "review":
        return codec.render_review("aapl", "2024Q2", {
            "version": 1, "cutoff": CUTOFF, "id": "q2-a",
            "publication": {"complete": False},
        })
    return Template((TEMPLATES / f"{role}.md").read_text()).substitute(SampleValues(VALUES))


@pytest.mark.parametrize("role", ROLES)
def test_role_template_renders_required_flat_obsidian_properties(role):
    codec = load()._markdown
    note = _render(role, codec)
    props, _ = codec.parse_note(note, role)
    assert props["finance_schema"] == 1 and props["finance_role"] == role
    assert ("title" in props and set(ROLES[role]) <= props.keys())
    fields = ROLES[role] or ("title",)
    for missing in fields:
        without_property = re.sub(rf"(?m)^{missing}:.*\n", "", note, count=1)
        with pytest.raises(ValueError, match="invalid"):
            codec.parse_note(without_property, role)


@pytest.mark.parametrize("role, property_edit", [
    ("quarter-navigation", ('fiscal_quarter: "2024Q2"', 'fiscal_quarter: "FY2024"')),
    ("synthesis", (f'as_of: "{CUTOFF}"', 'as_of: "2024-08-31T12:00:00"')),
    ("source-registration", ('source_version: "q2-v1"', 'source_version: [v1]')),
    ("technical-analysis", ('status: "partial"', 'status: "unknown"')),
    ("review", ("title: aapl 2024Q2 Research review", "title:\n  nested: x")),
])
def test_role_template_rejects_invalid_obsidian_values(role, property_edit):
    codec = load()._markdown
    note = _render(role, codec)
    assert property_edit[0] in note
    with pytest.raises(ValueError, match="invalid"):
        codec.parse_note(note.replace(*property_edit, 1), role)


@pytest.mark.parametrize(("role", "checkpoints"), [
    ("financial-analysis", ("Comparable periods and metrics", "Earnings and cash reconciliation",
                            "Liquidity and financing")),
    ("operating-analysis", ("Operating driver comparison", "Durability and competing explanations")),
    ("industry-and-competition", ("Independent market and peer comparison", "Competitive position and counterevidence")),
    ("forward-forecast", ("Management guidance", "Analyst scenarios and assumptions", "Prior forecast reconciliation")),
    ("valuation-and-risk", ("Model and dated inputs", "Fair-value range and sensitivity", "Risk and observable triggers")),
    ("technical-analysis", ("Price and volume basis", "Trend, levels and invalidation", "Comparison with fair value")),
    ("synthesis", ("Material changes", "Thesis and counterevidence", "Short-, medium- and long-term outlook and recommendations")),
])
def test_analysis_template_exposes_material_checks_as_separate_sections(role, checkpoints):
    note = _render(role, load()._markdown)
    sections = re.findall(r"(?m)^## (.+)$", note)
    assert sections[:2] == ["Research question", "Conclusion"]
    assert sections[2:2 + len(checkpoints)] == list(checkpoints)
    assert sections[-2:] == ["Sources and comparison basis", "Unresolved checks and impact"]


def test_review_render_round_trips_shared_source_data():
    shared = {"value": 124, "unit": "USD"}
    review = dict(id="r1", cutoff="2024-08-31T23:59:59+00:00", publication={"complete": False},
                  units={"financial": {"projection": shared}, "identity": {"projection": shared}})
    markdown = load()._markdown
    _, restored = markdown.record(markdown.render_review("aapl", "2024Q3", review), "review")
    assert restored == review


def test_generated_overview_exposes_changes_and_gaps_before_record():
    codec = load()._markdown
    review = {
        "id": "q2-a", "cutoff": CUTOFF, "publication": {"complete": False},
        "research": {
            "changes": "Higher sales and slower cash conversion <details>",
            "gaps": ["Peer comparison still pending"],
        },
    }
    note = codec.render_quarter_overview("aapl", "2024Q2", review, "Quarter results",
                                         [("Financial Analysis", "financial%20analysis.md")])
    visible = note.split("## Research record")[0]
    assert "Higher sales and slower cash conversion &lt;details&gt;" in visible
    assert "Peer comparison still pending" in visible
    assert "[Financial Analysis](financial%20analysis.md)" in visible
    assert codec.record(note, "quarter-overview")[1] == review


@pytest.mark.parametrize("role, record, heading, link", [
    ("source", {"id": "filing", "identity": "v1", "raw_ref": "data/raw/filing.html"},
     "Original and applicability", "../raw/filing.html"),
    ("method", {"id": "comparison", "identity": "v1", "content_ref": "data/materials/method.txt"},
     "Method and limits", "../materials/method.txt"),
])
def test_captured_registration_exposes_evidence_before_record(role, record, heading, link):
    codec = load()._markdown
    note = codec.render_registration("aapl", role, record)
    visible = note.split("## Research record")[0]
    assert heading in visible and link in visible and "## Limits" in visible
    assert codec.record(note, role + "-registration")[1] == record


@pytest.mark.parametrize(("destination", "rendered"), [
    ("https://www.federalreserve.gov/example.htm#table", "https://www.federalreserve.gov/example.htm#table"),
    ('https://example.org/report.pdf "Report"', "https://example.org/report.pdf"),
    ("<https://example.org/report.pdf#page=2>", "https://example.org/report.pdf#page=2"),
    ("https://example.org/Company_(inc)", "<https://example.org/Company_(inc)>"),
])
def test_portable_source_context_retains_public_links_on_recapture(destination, rendered):
    codec = load()._markdown
    authored = Template((TEMPLATES / "source-registration.md").read_text()).substitute(
        SampleValues(VALUES, source_link_and_basis=(
            f"[Federal Reserve]({destination}) "
            "and [local notes](../notes.md)."
        )),
    )
    record = {"id": "fed", "identity": "v1", "raw_ref": "data/raw/source.txt"}
    context = codec.registration_context(authored, "source-registration", captured=False)
    for _ in range(2):
        captured = codec.render_registration("aapl", "source", record, narrative=context)
        assert f"[Federal Reserve]({rendered})" in captured
        assert "and local notes." in captured
        assert "../notes.md" not in captured
        context = codec.registration_context(captured, "source-registration", captured=True)


def test_synthesis_template_gives_each_horizon_an_outlook_and_a_recommendation():
    template = Template((TEMPLATES / "synthesis.md").read_text())
    horizons = ("short", "medium", "long")
    values = SampleValues(VALUES, **{
        f"{horizon}_{field}": f"{horizon} {field}"
        for horizon in horizons
        for field in ("window", "outlook", "recommendation", "basis")
    })
    for horizon in horizons:
        values[f"{horizon}_reassessment"] = f"| {horizon} condition | Reassess outlook | Source note |"
    body = template.substitute(values)
    for horizon in horizons:
        section = body.split(f"### {horizon.title()} term\n", 1)[1].split("\n#", 1)[0]
        assert f"| Outlook | {horizon} outlook |" in section
        assert f"| Investment recommendation | {horizon} recommendation |" in section
        assert f"**Basis and counterevidence**\n\n{horizon} basis" in section
        assert "| Reassessment condition | Effect on judgment or action | Source |" in section
        assert f"| {horizon} condition | Reassess outlook | Source note |" in section
