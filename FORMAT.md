# JSON mode · RC2
Write explanations in English unless another language is requested. Keep quotations verbatim and proposed translations in Japanese.

Return one JSON object without markdown. These nine fields are required for new reviews.

- source, target, context — copy the three original strings exactly.
- verdict — OK, ERROR or HOLD.
- source_quote, target_quote — nonempty verbatim spans. For omissions quote nearby words.
- reason — specific evidence. For HOLD end with the missing-context question (? or ？).
- repair — full minimal correction for ERROR. Empty string for OK and HOLD.
- recommendation — always include this object, even with OK.

| Field | Rule |
|---|---|
| action | REFINE or KEEP for OK/ERROR. CLARIFY for HOLD. |
| text | Full optional translation for REFINE, different from both original and mandatory repair. Otherwise empty string. |
| rationale | Specific benefit, reason to keep, or concrete clarification step. |
| recheck | Explain what you checked against the source and any unresolved constraint. |
| risk | LOW, MEDIUM or HIGH residual risk. HOLD cannot be LOW. |
| adjudication | Boolean. True for HOLD or HIGH. False does not grant approval. |

For multiple material errors, use the existing reason field to distinguish issues. Select verbatim source and target anchors (one contiguous string per field); the local checker only checks these literal fields and the record structure. It cannot establish the truth or completeness of other explanations, quotations inside reason, or the repair. A human must review them. Do not introduce new fields into the nine-field contract.

Use --require-recommendation for new reviews. Legacy eight-field files remain readable without this option. To use the previous checker, remove recommendation from a copy only.
