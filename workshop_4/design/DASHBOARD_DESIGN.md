# Dashboard design - W4-02

Date: 2026-11-27. Status: first layout/interaction specification for review.
The PNGs are labeled wireframes with no invented measurements, curves or maps;
they are not screenshots of a running application. No personal review approval
is inferred. Component IDs match [the Gold mapping](../GOLD_DASHBOARD_MAPPING.md).

**Implementation follow-up:** the layouts now have actual running Dash applications
and browser screenshots; see [the app guide](../DASHBOARDS.md). The design PNGs
remain wireframes and are never substituted for runtime evidence.

## Course basis and design direction

Follow Workshop_4.pdf pages 2-6 and DataVisualization.pdf logical slides 25-33,
linked in [the course review](../../docs/reports/2026-11-27-workshop4-kickoff.md):
layout before coding, audience-specific narrative, top-left priority, purposeful
charts, accessible colors, source/axis/units context, filters/hover and two apps.

Proposed implementation: Dash + Plotly + Dash Bootstrap Components, with shared
loader, labels and status components. Dependency versions/startup are W4-04 work,
not an existing environment claim. Layout uses a 12-column Bootstrap grid at
1920x1080: context at top, four summary cards, main comparisons, evidence/details.
Narrower widths stack columns; avoid horizontal scrolling and use table paging.

Background #F3F6FA, panel white, heading #17324D, primary series #0072B2, second
series #E69F00. Tone: positive #009E73, neutral #777777, negative #D55E00, always
with text labels/legend so color is not the only cue. Numeric axes start at zero
for count/rate bars; temperature axes may use a clearly labeled appropriate
range. Do not use 3D, decorative gauges, fake smooth trends or unlike-unit dual axes.
These are proposed design tokens, not an assertion of audited accessibility.

## Governance - technical reviewer - port 8050

Question: What data was processed, what does its quality mean, and which groups
need inspection? First show identity/coverage, then quality and temporal volume,
then method/provenance details.

![Governance layout wireframe](governance_wireframe.png)

- Header: project/team/topic, historical status, verified batch and generated time.
- Context row: source selector and manual Refresh, then clearly scoped panel controls.
- Cards: G01 unique records, G02 missingness for a selected field, G03 duplicate
  business keys and G04 structural compliance. Full-batch label stays visible
  when the volume chart's month range changes.
- Main row: G05 horizontal missingness bars; G06 observation/event-month volume.
  G06 is not labeled ingestion frequency until audit-time Gold is available.
- Second row: G07 IQR/Z-score review with variable/unit/population controls;
  G08 snapshot replay versus unique records and known coverage gaps.
- Detail row: G09 paged quality ledger, denominator/method/status/threshold
  context and batch-level source references. No claim of raw-record drill-down.

Hover includes the relevant source, period, variable/unit, count or n/N and method.
Use explicit availability labels rather than all-green compliance styling.
No numeric warning threshold is proposed without the policy/Gold gate.

## Storytelling - functional weather analyst - port 8051

Question: What was reported, how did it vary, and what can we responsibly infer?
Keep statewide reported events and station-only measurements visually distinct.

![Storytelling layout wireframe](storytelling_wireframe.png)

- Header/context: project, Team 9, historical period, selected batch, Refresh and
  clear source coverage. Use plain English labels and visible units.
- Cards S01-S04: reported NOAA records, station scope, actual narrative coverage
  and an explicit current/county/CHI readiness message. Never a placeholder score.
- Main row S05-S07: monthly event activity, separate GHCN temperature/rain view
  and source-volume small multiples. A station line is not Oklahoma-wide weather.
- Text section S08-S10: guide-required three-category tone donut, weighted monthly
  tone timeline and top-five keyword bars for one selected NOAA 2021 group.
  Frequency bars can use associated tone color because the actual JSON includes
  mean_keyword_sentiment. State the lexical interpretation and bounded corpus.
- S11 summary: a short template populated from the selected figures and limitations,
  not unsupported cause, prediction or advice.
- S12 visible explanatory panel: predictive perspective and known limits, alongside
  a note that future monitoring priorities are not emergency recommendations.

Wireframe boxes combine some adjacent charts to show hierarchy. Implementation
must provide each mapped chart (including a distinct tone timeline) in the actual
layout, using subpanels/tabs where needed. Do not treat a box label as implemented
coverage or use this design PNG as evidence of a working chart.

## Predictive perspective - approved wording for the plan

> This system does not forecast future weather hazards. Historical seasonal
> patterns provide context for interpreting current conditions, but they are not
> predictions. Predictive modeling remains future work and would require a
> defined prediction target, suitable data, and temporal validation.

Until current comparison exists, add: "This version displays historical
observations; it does not yet compare live conditions with a seasonal baseline."
If showing a historical mean/trend, label it context, not expected future weather.
No forecast card, extrapolated future line, model score or trained-model claim.

## Interaction and state specification

1. Initial load: validate one manifest/same-batch pair before drawing; show loading
   then verified historical context. Start with real dataset coverage, not today's
   dates or a live-status badge.
2. Refresh: manual button first; show progress/last-good identity. Replace both
   frames only after validation, update filter options, reset invalid selections.
3. Source/date controls: source affects compatible panels; dates affect only
   time-grained metrics. Panel subtitles explain independent quality/text scopes.
4. A source with no matching variable disables that choice; years without text
   display "No narrative coverage for this selection" rather than neutral tone.
5. Empty selection is not source outage; unavailable scale is not zero outliers;
   failed checksum/schema is not ordinary no-data. Render separate messages.
6. Historical context, predictive limit and source annotations remain visible
   after filters. Do not hide limitations in hover-only content.
7. County/current/CHI panels stay explicit pending states until upstream evidence
   supports them. No fake map, coordinates, present-day status or zero-risk card.
8. Keyboard-focus labels, non-color status cues, readable axis ticks and legends
   are implementation acceptance checks, not claims of completed testing.

## Visual and functional acceptance before screenshots

- Both actual apps independently start at 8050/8051; all required charts populated
  from the verified Gold batch or explicitly unavailable with documented guide gaps.
- Layout at 1920x1080 has readable text, no overlap/clipping/horizontal scroll;
  detail tables paginate/scroll within their region as appropriate.
- Chart units, source scopes and date semantics survive filtering and refresh.
- Source-volume comparison does not equate unlike populations or sum magnitudes.
- Tone counts/weighted trend and keyword frequency/order match the mapped Gold.
- Predictive text and historical-only limitations are present in the functional app.
- Capture runtime screenshots only after the actual pipeline and app checks pass.

Recreate design PNGs using `python scripts/workshop_4/create_wireframes.py`
with Pillow installed. No Dash app or HTML profiling export is executed by that
script. Both 1920x1080 wireframes were visually inspected during this design step.
