# Data visualization

A visualization should answer a real question and support a decision. Start from the objects, units, time window, comparison, and action; a row of KPI cards and a large chart are not a default information architecture.

## Establish the question and data contract

Name the main question, the finding the current data supports, and what someone can do next. List the supporting questions that deserve a region. Give the main question appropriate emphasis without hiding other time-sensitive information.

Define the scope and provenance of the data: account, filter, period, timezone, units, aggregation, freshness, and whether values are measured, estimated, forecast, or sample. Use the same source value wherever the same fact appears.

Compute totals and changes from the underlying data rather than typing them independently into a mockup. Verify relationships between displayed values at the precision shown to users. If rounded components and a rounded total differ, choose and explain a coherent display policy.

## Choose the form from the comparison

| Question | Forms to consider |
| --- | --- |
| What is the exact value or which record needs action? | A number with context, a table, or an actionable list. A chart may add nothing. |
| How has a measure changed over time? | A line on a true time axis; columns for separate period quantities. |
| Which categories are larger or smaller? | Aligned bars, often sorted by the comparison that matters. |
| How are observations distributed? | A histogram with meaningful bins, a dot plot, or another distribution view suited to the sample. |
| How do parts contribute to a whole? | A stacked bar or a small set of clearly labeled shares; use a ring only when its coarse comparison is sufficient. |
| How far is the result from a target or limit? | A progress or bullet-style display with the target and remaining or excess amount visible. |
| When do events, work, or capacity overlap? | A timeline, calendar, or matrix with shared axes and recognizable entities. |
| Does location change the decision? | A map with useful geographic context; a list or table may serve magnitude comparison better. |

Use multiple series when their comparison is the question. Split or provide controls when combining unrelated measures hides their meaning. Prefer a small number of clear views over repeating charts that say the same thing.

## Encode values honestly

- Bars and other length encodings generally need a zero baseline. If a line's range is narrowed to show change, make the scale and context clear; do not exaggerate a small difference through an undisclosed axis.
- Use actual spacing for dates and continuous values. Missing observations are gaps or explicit missing states, not zeros or invented interpolated data.
- Keep zero, unavailable, not applicable, and not yet measured distinct. Do not add a minimum visible progress stub that turns zero into a positive value.
- Name the baseline for every relative change: previous period, target, typical day, or another explicit comparator. A percentage change from zero is undefined; use an appropriate absolute change or “new” state.
- Make units, precision, intervals, and signs consistent. Align tabular numeric values and include enough context to interpret abbreviated values.
- Show forecasts and uncertainty distinctly from observations. Do not let smoothed curves imply measurements or precision the data does not support.
- Keep filters and date ranges visibly scoped to the views they affect. Changing a filter must update its numbers, labels, annotations, and empty states together.

## Direct attention to the finding

Give a meaningful event, threshold, anomaly, or comparison an annotation when it explains the result. The headline should not claim a cause the data cannot establish. Put the relevant action near the evidence when the interface supports acting on it.

Use restrained axes and gridlines that assist reading without competing with the data. Direct labels can remove the need for a legend. When a legend is necessary, build its labels and swatches from the same series definitions as the marks, and include only present or intentionally selectable series.

Keep a series or entity's color stable across related views. Interpret positive and negative according to the metric: rising errors and falling delivery time have different implications. Pair color with text, symbols, line style, pattern, or position where meaning depends on distinguishing series or states. See [color](color.md).

Avoid decorative charts in summaries when they add no evidence. A small number with its period, baseline, and consequence can be more useful than a visually prominent plot with almost no data.

## Support access, density, and adaptation

- Keep labels readable at the actual size; reserve space for long annotations, localized numbers, and axis endpoints. Recalculate placement after the real fonts load when necessary.
- Provide the significant finding and access to essential values without requiring precise pointer hover. Use reachable controls, keyboard behavior, or a suitable textual/table alternative.
- At smaller widths, reduce irrelevant tick density, reflow supporting content, change orientation, or provide clear scrolling. Do not silently drop important categories or make the chart unreadably small.
- Preserve the working interface's useful density and comparison patterns. A chart's prominence should reflect the question it answers, not the space a template happens to offer.

## Verify with representative data

Exercise short and long histories, zeros, missing values, negative values, unusually large values, ties, outliers, filtered emptiness, stale/error states, and real label lengths as applicable. Check arithmetic, scales, ordering, units, and filter consistency separately from visual quality.

Inspect the actual rendered chart and interactions at supported sizes and themes. Record the data fixture and the question the visualization answers so a reviewer can reproduce the conclusion. A beautiful chart with incoherent data fails its purpose.

Practitioner source context: [design sources](sources.md).
