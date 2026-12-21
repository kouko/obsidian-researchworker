# Callouts Reference

## Basic Callout

```markdown
> [!note]
> This is a note callout.

> [!info] Custom Title
> This callout has a custom title.

> [!tip] Title Only
```

## Foldable Callouts

```markdown
> [!faq]- Collapsed by default
> This content is hidden until expanded.

> [!faq]+ Expanded by default
> This content is visible but can be collapsed.
```

## Nested Callouts

```markdown
> [!question] Outer callout
> > [!note] Inner callout
> > Nested content
```

## Supported Callout Types

These are project authoring suggestions, not semantic restrictions enforced by Obsidian or measured improvements in agent selection. Aliases share the default style of their base type; listing each name separately does not create a new rendering feature. Near-synonym choices are guidance, not classification errors. Ordinary quotations need not become callouts.

Names and alias relationships follow [Obsidian Help](https://help.obsidian.md/callouts). Colors and icons below describe default styles; themes and CSS may override them.

| Name | Base type / shared style | Default color / icon | Suggested use |
|------|--------------------------|----------------------|---------------|
| `note` | `note` | Blue, pencil | Supplementary explanation or a side note. |
| `abstract` | `abstract` | Teal, clipboard | An overview of a whole study, including purpose, scope, method and findings. |
| `summary` | `abstract` (alias) | Teal, clipboard | The main conclusion or a section summary. |
| `tldr` | `abstract` (alias) | Teal, clipboard | Very short takeaways for a quick read. |
| `info` | `info` | Blue, info | Background, definitions or prerequisites for understanding. |
| `todo` | `todo` | Blue, checkbox | Concrete work that remains to be done. |
| `tip` | `tip` | Cyan, flame | Practical advice the reader can apply. |
| `hint` | `tip` (alias) | Cyan, flame | A clue that helps the reader reason or investigate. |
| `important` | `tip` (alias) | Cyan, flame | A key condition or fact the reader should not overlook. |
| `success` | `success` | Green, checkmark | An achieved outcome supported by evidence, not a claim that all findings are correct. |
| `check` | `success` (alias) | Green, checkmark | A performed check that passed, stating its scope. |
| `done` | `success` (alias) | Green, checkmark | Completed work or a milestone, without implying that its intended impact was achieved. |
| `question` | `question` | Yellow, question mark | An unresolved question requiring an answer or verification. |
| `help` | `question` (alias) | Yellow, question mark | Support resources or guidance for overcoming a difficulty. |
| `faq` | `question` (alias) | Yellow, question mark | A common question with an established answer. |
| `warning` | `warning` | Orange, warning | A risk or limitation affecting interpretation or action. |
| `caution` | `warning` (alias) | Orange, warning | Conditions to watch when performing a particular operation. |
| `attention` | `warning` (alias) | Orange, warning | An item or change needing particular attention, not necessarily urgent. |
| `failure` | `failure` | Red, X | An outcome or check that did not meet its stated criterion. |
| `fail` | `failure` (alias) | Red, X | The same role as failure; prefer failure in ordinary prose. |
| `missing` | `failure` (alias) | Red, X | Missing data, evidence or required items; absence alone is not disproof. |
| `danger` | `danger` | Red, zap | A risk of serious loss or irreversible consequences. |
| `error` | `danger` (alias) | Red, zap | An observed error, invalid input or processing exception. |
| `bug` | `bug` | Red, bug | A confirmed software defect, not an unexplained outage. |
| `example` | `example` | Purple, list | A concrete case or demonstration, labelled as real, hypothetical or illustrative. |
| `quote` | `quote` | Gray, quote | A direct quotation retaining the original wording and identifying its source. |
| `cite` | `quote` (alias) | Gray, quote | A highlighted source and supporting passage, with a source link rather than a claim of verification. |

## Custom Callouts (CSS)

```css
.callout[data-callout="custom-type"] {
  --callout-color: 255, 0, 0;
  --callout-icon: lucide-alert-circle;
}
```
