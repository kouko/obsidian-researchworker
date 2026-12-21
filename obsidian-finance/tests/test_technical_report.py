# concern: a default technical-analysis save must not leave a raw price snapshot or any other machine file in the vault
"""Publication and date evidence for standalone technical analysis."""

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills/technical-analysis/scripts"))

from report import render_report, save_report

NOTE = "# Outlook\n\n![Price and volume]({{chart}})\n"
NOTE_WITH_SOURCE = NOTE + "[Snapshot]({{source}})\n"


@pytest.fixture
def report():
    horizons = [
        dict(
            name=name, length=length, observed_start="2023-02-28",
            observed_end="2024-02-29", outlook_start="2024-03-01",
            outlook_end=end, trend="up", levels={}, metrics={},
            evidence=["Observed price increased."], limitations=[],
            trigger="Watch the next close.", invalidation="Reassess below support.",
        )
        for name, length, end in [
            ("short", "3 weeks", "2024-03-21"),
            ("medium", "3 months", "2024-05-29"),
            ("long", "1 year", "2025-02-28"),
        ]
    ]
    horizons[-1].update(
        observed_start=None, observed_end=None, trend="insufficient",
        evidence=[], limitations=["Insufficient long-term evidence."],
    )
    return dict(
        ticker="TEST", timezone="America/New_York", source="Fixture",
        adjustment="unadjusted", available_at="2024-02-29T17:00:00-05:00",
        cutoff="2024-02-29T17:00:00-05:00", snapshot_id="fixture-id",
        method="fixture-method", exclusions=["Incomplete bar excluded."],
        bars=[dict(date="2024-02-29", open=10, high=12, low=9, close=11, volume=10)],
        horizons=horizons,
    )


def test_reports_three_dated_outlooks_and_evidence(report):
    rendered = render_report(report)
    for length, end in [("3 weeks", "2024-03-21"), ("3 months", "2024-05-29"), ("1 year", "2025-02-28")]:
        assert length in rendered and end in rendered
    for item in ("2023-02-28", "2024-02-29", "2024-03-01", "Insufficient long-term evidence",
                 "fixture-id", "fixture-method", "Incomplete bar excluded", "unadjusted"):
        assert item in rendered


def test_renders_distinct_pattern_evidence_gaps(report):
    report["horizons"][0]["patterns"] = {"status": "no_match", "matches": []}
    report["horizons"][1]["patterns"] = {
        "status": "insufficient", "matches": [], "reason": "Missing session 2024-02-02.",
    }
    rendered = render_report(report)
    assert "Daily chart patterns: no supported pattern matched." in rendered
    assert "Daily chart patterns: insufficient data. Missing session 2024-02-02." in rendered


def test_save_note_chart_and_source(report, tmp_path):
    evidence = {**report, "evidence": "Captured at source"}
    note = save_report(
        report, evidence, tmp_path, "research.md", note_markdown=NOTE_WITH_SOURCE, retain_snapshot=True,
    )
    assert note == tmp_path / "research.md"
    assert "research.chart.svg" in note.read_text()
    chart = tmp_path / "research.chart.svg"
    assert "Volume" in chart.read_text()
    source = json.loads((tmp_path / "research.source.json").read_text())
    assert source["snapshot_id"] == "fixture-id"
    assert source["evidence"] == "Captured at source"


def test_note_collision_keeps_existing_content_and_cleans_own_assets(report, tmp_path):
    note = tmp_path / "research.md"
    note.write_text("keep me")
    with pytest.raises(FileExistsError):
        save_report(report, report, tmp_path, note.name, note_markdown=NOTE)
    assert note.read_text() == "keep me"
    assert list(tmp_path.iterdir()) == [note]


def test_attachment_collision_preserves_existing_asset(report, tmp_path):
    asset = tmp_path / "research.chart.svg"
    asset.write_text("keep me")
    with pytest.raises(FileExistsError):
        save_report(
            report, report, tmp_path, "research.md", note_markdown=NOTE_WITH_SOURCE, retain_snapshot=True,
        )
    assert asset.read_text() == "keep me"
    assert list(tmp_path.iterdir()) == [asset]


def test_vault_confinement_skips_symlinks(report, tmp_path):
    vault = tmp_path / "vault"
    vault.mkdir()
    (vault / "escape").symlink_to(tmp_path, target_is_directory=True)
    with pytest.raises(OSError):
        save_report(report, report, vault, "escape/research.md", note_markdown=NOTE)
    with pytest.raises(ValueError):
        save_report(report, report, vault, "../research.md", note_markdown=NOTE)
    assert not (tmp_path / "research.md").exists()


def test_interrupted_publication_cleans_only_its_assets(report, tmp_path, monkeypatch):
    original_link = os.link
    existing = tmp_path / "other.md"
    existing.write_text("prior note")

    def fail_on_chart(source, destination, **kwargs):
        if destination.endswith(".svg"):
            raise OSError("interrupted publication")
        return original_link(source, destination, **kwargs)

    monkeypatch.setattr(os, "link", fail_on_chart)
    with pytest.raises(OSError, match="interrupted publication"):
        save_report(
            report, report, tmp_path, "research.md", note_markdown=NOTE_WITH_SOURCE, retain_snapshot=True,
        )
    assert list(tmp_path.iterdir()) == [existing]
    assert existing.read_text() == "prior note"


def test_cli_retains_original_snapshot_for_exact_cutoff_replay(tmp_path):
    payload = {
        "ticker": "TEST", "timezone": "America/New_York", "source": "Deliberate fixture",
        "adjustment": "unadjusted", "evidence": "Test capture",
        "available_at": "2024-02-29T17:00:00-05:00",
        "bars": [
            {"date": "2024-02-28", "session_close": "2024-02-28T16:00:00-05:00",
             "open": 10, "high": 12, "low": 9, "close": 11, "volume": None},
            {"date": "2024-02-29", "session_close": "2024-02-29T16:00:00-05:00",
             "open": 11, "high": 13, "low": 10, "close": 12, "complete": False},
        ],
    }
    original = tmp_path / "input.json"
    original.write_text(json.dumps(payload))
    markdown = tmp_path / "localized.md"
    markdown.write_text("# 技術分析\n\n![價量圖]({{chart}})\n[快照]({{source}})\n", encoding="utf-8")
    cli = Path(__file__).resolve().parents[1] / "skills/technical-analysis/scripts/report.py"
    command = [sys.executable, str(cli)]
    first = subprocess.run(
        [*command, str(original), "--vault", str(tmp_path.resolve()), "--note", "outlook.md",
         "--note-markdown", str(markdown), "--keep-snapshot"],
        check=True, capture_output=True, text=True,
    )
    retained = tmp_path / "outlook.source.json"
    assert json.loads(retained.read_text()) == payload
    assert "[快照](outlook.source.json)" in (tmp_path / "outlook.md").read_text()
    replay = subprocess.run([*command, str(retained)], check=True, capture_output=True, text=True)
    assert first.stdout == replay.stdout
    assert "trading session was incomplete" in replay.stdout


@pytest.mark.parametrize("heading, chart_label, source_label", [
    ("技術分析", "價量圖", "原始快照"),
    ("テクニカル分析", "価格と出来高", "元のスナップショット"),
    ("Technical outlook", "Price and volume", "Retained input snapshot"),
])
def test_save_localized_note_keeps_prose_and_linked_evidence(
    report, tmp_path, heading, chart_label, source_label,
):
    source = {**report, "evidence": "Captured at source"}
    markdown = (
        f"# TEST {heading}\n\n2024-02-29 · 11 · Fixture\n\n"
        f"![{chart_label}]({{{{chart}}}})\n"
        f"[{source_label}]({{{{source}}}})\n"
    )
    note = save_report(
        report, source, tmp_path, "research notes.md", note_markdown=markdown, retain_snapshot=True,
    )
    assert note.read_text() == markdown.replace(
        "{{chart}}", "research%20notes.chart.svg",
    ).replace("{{source}}", "research%20notes.source.json")
    assert json.loads((tmp_path / "research notes.source.json").read_text()) == source
    assert (tmp_path / "research notes.chart.svg").is_file()


def test_save_localized_note_with_no_chart_uses_only_source(report, tmp_path):
    report["bars"] = []
    note = save_report(
        report, report, tmp_path, "research.md",
        note_markdown="# 技術分析\n\n[原始快照]({{source}})\n", retain_snapshot=True,
    )
    assert "[原始快照](research.source.json)" in note.read_text()
    assert sorted(path.name for path in tmp_path.iterdir()) == ["research.md", "research.source.json"]


def test_localized_note_missing_attachment_is_not_published(report, tmp_path):
    with pytest.raises(ValueError, match="Markdown link"):
        save_report(
            report, report, tmp_path, "research.md", note_markdown="# Missing links\n", retain_snapshot=True,
        )
    assert list(tmp_path.iterdir()) == []


# Guards against: a default save leaving raw price data beside the note and its chart.
def test_default_note_and_svg(report, tmp_path):
    report["bars"][0].update(date="2024-02-28", session_close="2024-02-28T16:00:00-05:00")
    report["evidence"] = "Test capture"
    original = tmp_path / "input.json"
    original.write_text(json.dumps(report))
    markdown = tmp_path / "draft.md"
    text = "# 技術分析\n\nFixture · 2024-02-29T17:00:00-05:00 · unadjusted\n\n![價量圖]({{chart}})\n"
    markdown.write_text(text, encoding="utf-8")
    vault = tmp_path / "vault"
    vault.mkdir()
    cli = Path(__file__).resolve().parents[1] / "skills/technical-analysis/scripts/report.py"
    command = [
        sys.executable, str(cli), str(original), "--vault", str(vault),
        "--note-markdown", str(markdown), "--note",
    ]
    first = subprocess.run([*command, "routine.md"], capture_output=True, text=True)
    assert first.returncode == 0, first.stderr
    assert (vault / "routine.md").read_text() == text.replace("{{chart}}", "routine.chart.svg")
    assert sorted(path.name for path in vault.iterdir()) == ["routine.chart.svg", "routine.md"]

    if os.geteuid():  # Root ignores folder permissions.
        vault.chmod(0o500)
        try:
            blocked = subprocess.run([*command, "blocked.md"], capture_output=True, text=True)
        finally:
            vault.chmod(0o700)
        assert blocked.returncode == 1
        assert str(vault / "blocked.md") in blocked.stderr

    markdown.write_text(text + "[快照]({{source}})\n", encoding="utf-8")
    stale = subprocess.run([*command, "stale.md"], capture_output=True, text=True)
    assert stale.returncode == 1
    assert "{{source}}" in stale.stderr
    for draft in ("# 技術分析\n", text + "![價量圖]({{chart}})\n"):
        markdown.write_text(draft, encoding="utf-8")
        miscounted = subprocess.run([*command, "stale.md"], capture_output=True, text=True)
        assert miscounted.returncode == 1
        assert "{{chart}} exactly once" in miscounted.stderr
    assert sorted(path.name for path in vault.iterdir()) == ["routine.chart.svg", "routine.md"]


# Guards against: a save that falls back to the machine-rendered report when no note was prepared.
def test_save_without_prepared_note_rejected(report, tmp_path):
    report["bars"][0]["session_close"] = "2024-02-29T16:00:00-05:00"
    report["evidence"] = "Test capture"
    original = tmp_path / "input.json"
    original.write_text(json.dumps(report))
    vault = tmp_path / "vault"
    vault.mkdir()
    cli = Path(__file__).resolve().parents[1] / "skills/technical-analysis/scripts/report.py"
    result = subprocess.run(
        [sys.executable, str(cli), str(original), "--vault", str(vault), "--note", "research.md"],
        capture_output=True, text=True,
    )
    assert result.returncode == 2
    assert "--note-markdown" in result.stderr
    assert list(vault.iterdir()) == []
    unsaved = subprocess.run(
        [sys.executable, str(cli), str(original), "--keep-snapshot"], capture_output=True, text=True,
    )
    assert unsaved.returncode == 2
    assert "--keep-snapshot requires" in unsaved.stderr
