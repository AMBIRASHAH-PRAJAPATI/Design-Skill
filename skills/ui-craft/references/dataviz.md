# Charts and tables

Table when readers look up exact values or compare many attributes; a single number when there is one fact; chart when shape, trend or comparison matters.

| Question | Chart |
|---|---|
| Change over time | line; columns for few periods |
| Compare categories | sorted bar |
| Part of whole | stacked bar; donut only for 2-4 parts |
| Distribution | histogram, box, strip |
| Relationship | scatter |

Bars start at zero; label directly; state units, period and source; never invent data. Mobile: fewer ticks, horizontal bars, tap for values. Accessibility: title and text summary, data table alternative, not colour alone, keyboard access to values. States: loading, empty, partial, error.

| Library | Fits | Limit |
|---|---|---|
| Recharts | React dashboards | SVG cost with many points |
| Chart.js | simple canvas charts | canvas needs a text alternative |
| ECharts | large data, many types | bundle size; import modules |
| Observable Plot | fast exploratory charts | less bespoke interaction |
| D3 | custom forms | most effort |
| visx / Bklit UI | React composition on D3 ideas | more assembly |
