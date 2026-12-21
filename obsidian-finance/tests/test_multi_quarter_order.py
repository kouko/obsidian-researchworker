"""Pin: a multi-quarter request in the three quarterly skills fills consecutive
quarters and writes them oldest first, with a default historical cutoff
(spec 2026-12-16-multi-quarter-oldest-first REQ-1..REQ-7). Agents wrote newer
quarters first, so a newer quarter could not compare against the forecast saved
by the previous one.
"""

# Guards against: a quarterly skill drops or negates its multiple-quarters rule
# (oldest-first order, gap filling, default cutoff, single-quarter scope), so
# an agent writes newer quarters first or invents a cutoff, violating REQ-1..REQ-7.

import re
from pathlib import Path

import pytest

SKILLS = Path(__file__).resolve().parents[1] / "skills"
EN = {
    "marker": "multiple quarters",
    "verb": re.compile(r"\b(research|save|write|set|ask|follows)\b", re.I),
    "negation": re.compile(r"\b(not|never|no|cannot|without)\b|n't\b", re.I),
    "split": r"(?<=[.;!?])\s+",
}
ZH = {
    "marker": "多季",
    "verb": re.compile(r"研究|儲存|寫|設為|請|照"),
    "negation": re.compile(r"不|未|無|沒|勿|非|毋"),
    "split": r"(?<=[。；])",
}
LANG = {"us": EN, "industry": EN, "tw": ZH}
PATH = {skill: SKILLS / f"{skill}-equity-research/SKILL.md" for skill in ("us", "tw")}
PATH["industry"] = SKILLS / "industry-research/SKILL.md"

ORDER = {"us": "oldest to newest", "industry": "oldest to newest", "tw": "從最舊到最新"}
RULES = {
    "gap_in_span_filled": {"us": "between the oldest and newest requested quarter",
                           "industry": "between the oldest and newest requested quarter",
                           "tw": "最舊與最新要求季度之間"},
    "gap_to_saved_filled": {"us": "after the latest such saved quarter",
                            "industry": "after the latest such saved quarter",
                            "tw": "之後、直到要求季度"},
    "no_saved_history_only_requested": {"us": "only the requested quarters",
                                        "industry": "only the requested quarters",
                                        "tw": "只寫要求的季度"},
    "default_cutoff_stated": {"us": "two weeks after the company's earnings release",
                              "industry": "the last day of the second month after the quarter ends",
                              "tw": "財報發布日後 2 週"},
    "unverified_release_asks": {"us": "the user for that quarter's cutoff",
                                "tw": "使用者提供該季截至時間"},
    "single_quarter_scoped": {"us": "existing steps", "industry": "existing steps", "tw": "原流程處理"},
}


def _affirms(paragraph, literal, lang, scoped=False):
    """True when one sentence has an affirmative verb before `literal` and no
    negation."""
    for sentence in re.split(lang["split"], " ".join(paragraph.split())):
        position = sentence.find(literal)
        if position < 0 or lang["negation"].search(sentence):
            continue
        if scoped and lang["marker"] not in sentence:
            continue
        if lang["verb"].search(sentence[:position]):
            return True
    return False


def _rule_paragraph(skill):
    text = PATH[skill].read_text(encoding="utf-8")
    return next(b for b in re.split(r"\n\s*\n", text) if LANG[skill]["marker"] in b)


@pytest.mark.parametrize("skill", ["us", "tw", "industry"],
                         ids=["us_oldest_first", "tw_oldest_first", "industry_oldest_first"])
def test_oldest_first(skill):
    assert _affirms(_rule_paragraph(skill), ORDER[skill], LANG[skill], scoped=True)


CASES = [(rule, skill) for rule, by_skill in RULES.items() for skill in by_skill]


@pytest.mark.parametrize("rule,skill", CASES, ids=[f"{r}-{s}" for r, s in CASES])
def test_rule_stated(rule, skill):
    assert _affirms(_rule_paragraph(skill), RULES[rule][skill], LANG[skill]), (
        f"{skill} SKILL.md multiple-quarters rule lacks an affirmative '{RULES[rule][skill]}'")


@pytest.mark.parametrize("sample,lang", [
    ("When one request names multiple quarters, do not research them from oldest to newest.", EN),
    ("同一公司一次要求多季時，不必研究並儲存，順序為從最舊到最新。", ZH),
], ids=["us_order_negated", "tw_order_negated"])
def test_order_negated(sample, lang):
    assert not _affirms(sample, ORDER["us"] if lang is EN else ORDER["tw"], lang, scoped=True)


def test_industry_order_negated():
    sample = "For multiple quarters, research them in any order, never oldest to newest."
    assert not _affirms(sample, "oldest to newest", EN, scoped=True)


def test_gap_fill_negated():
    sample = "Do not research a quarter between the oldest and newest requested quarter."
    assert not _affirms(sample, "between the oldest and newest requested quarter", EN)


def test_gap_fill_affirmative_accepted():
    sample = "Also research each quarter between the oldest and newest requested quarter."
    assert _affirms(sample, "between the oldest and newest requested quarter", EN)


def test_verb_only_inside_literal_rejected():
    assert not _affirms("多季時，只寫要求的季度。", "只寫要求的季度", ZH)


def test_rule_unscoped_rejected():
    sample = "Research and save quarters from oldest to newest."
    assert not _affirms(sample, "oldest to newest", EN, scoped=True)
