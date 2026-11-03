# Interface writing

Words establish the information architecture, expectations, and next action. Write for what this person knows and needs in this moment, using the product's actual objects and vocabulary.

## Let the content determine the structure

Before arranging a new or substantially redesigned surface, identify the reader, their first question, the answer or claim the surface leads with, the available evidence, and the action that follows.

For a persuasive page, outline the argument as claims paired with proof: what the product is, why a particular difference matters, evidence for that difference, practical terms, and the next action. Use the sections the argument needs; a stock sequence of hero, logos, three features, and testimonial is not an argument.

For a working interface, outline the questions and jobs: which records need attention, what explains their state, what the user can do, and what confirms the result. A block should contribute an answer or an action. Decorative summaries must not displace the task.

For reference content, organize around the questions readers bring and the concepts they need to understand. Navigation and headings should let them predict where an answer lives.

Use realistic content while shaping the layout. Short labels, populated lists, long names, empty results, and consequential errors are design material, not details to add after the mockup is approved.

## Write the message hierarchy

For each region or state, decide which fact matters first, what the user can do next, and which supporting detail changes that decision. Say each idea once. A heading and introduction that repeat one another consume attention without adding information.

- State what the thing is and does before relying on a slogan. Use concrete nouns, conditions, and units from the actual product.
- Preserve meaningful domain terms for an expert audience. Replace internal implementation language when it is irrelevant to the person's task.
- Give sections and destinations information scent: labels should predict their contents. Use the same term for the same object across navigation, controls, messages, and help.
- Keep headings concise enough for their role and available width. Test meaningful phrase breaks; do not enforce a universal word or line count across languages and content types.
- Distinguish facts supplied by the product from assumptions and samples. Do not invent customers, endorsements, performance claims, availability, prices, or numerical proof to fill a design.

## Write by function

| Function | Useful content |
| --- | --- |
| Action | The outcome, using a specific verb and object when needed: “Assign owner,” “Download invoices,” “Retry upload.” |
| Field | A persistent label, necessary requirements before submission, and a useful example only where it resolves ambiguity. |
| Validation | Which value needs attention, why when known, and how to correct it. Keep the message associated with that field. |
| Loading | The operation taking place; honest progress or expectations when available. Never invent completion percentages. |
| Empty state | Why there is nothing here and the next useful action. First use, no filter matches, missing permission, and load failure need different explanations. |
| Error | What failed, known consequences, and recovery. Keep valid work and avoid exposing an internal error code as the primary explanation. |
| Success | What completed and any consequence that changes the user's next step. Routine success can be brief. |
| Destructive action | The object, consequence, and recovery when available. Use action labels rather than ambiguous “Yes” and “OK.” |

Choose undo or confirmation according to consequence and recoverability. Do not add confirmations to every reversible action, or disguise irreversible consequences behind friendly copy.

| Before | After | Reason |
| --- | --- | --- |
| “Something went wrong.” | “The upload stopped. Your file is still selected. Try again.” | Names the failure, retained state, and available recovery, when those facts are true. |
| “No items.” | “No invoices match these filters. Clear filters.” | Distinguishes no results from an empty account. |
| “Continue” on a final destructive step. | “Delete project” with its known consequences nearby. | Makes the commitment understandable before activation. |
| A feature heading that could describe any competitor. | The specific capability or result supported by the supplied evidence. | Gives the section substance without inventing a differentiator. |

## Voice, context, and localization

Keep product voice consistent while adapting tone to urgency, uncertainty, or loss. Do not joke through failed payment, deletion, denied access, or blocked work. Avoid narrating implementation or design choices inside the product unless users need that information to decide.

Write complete translatable messages, with variables that can be reordered. Check pluralization, dates, currencies, units, text direction, and expansion. Do not concatenate fragments that assume English word order or abbreviate essential meaning to preserve a screenshot.

Use link text and accessible names that describe the destination or action. Pair icons and status colors with words where their meaning is not otherwise clear. Keep terminology and factual meaning intact when shortening.

## Verify in the actual path

Read the surface in order at representative widths, with real data and alternate states. Can someone identify what this is, why the displayed information matters, and what happens when they act? Check recovery, factual accuracy, accessible names, long values, localization, and tone in context.

Record unresolved content dependencies explicitly. Samples may help a prototype carry realistic density; they must be identifiable as samples and replaced or confirmed before being presented as product truth.

Practitioner source context: [design sources](sources.md).
