# concern: the Taiwan prose pin accepts a rewrite that drops "only" and tells the agent to infer an earlier starting quarter when nothing is saved (REQ-5, out of scope).
import test_multi_quarter_order as pin


def test_tw_no_saved_history_backfill_rewrite_rejected():
    """The pin must reject a Taiwan rule that back-fills before the requested quarters."""
    paragraph = pin._rule_paragraph("tw")
    original = "最舊要求季度以前的部分，已存季度為零時，請只寫要求的季度。"
    assert original in paragraph
    mutated = paragraph.replace(
        original, "最舊要求季度以前的部分，已存季度為零時，請往前推定起點補寫並寫要求的季度。")
    assert mutated != paragraph
    literal = pin.RULES["no_saved_history_only_requested"]["tw"]
    assert not pin._affirms(mutated, literal, pin.ZH)
