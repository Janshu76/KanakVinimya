import { useEffect, useMemo, useState } from 'react';
import type { EChartsOption } from 'echarts';
import type { Exports } from '../data/useExports';
import { EmptyState } from '../components/States';
import { ChartCard } from '../components/ChartCard';
import { colorToken, formatBps, formatPercent, formatRupees, numberIN } from '../lib/format';
import { snapToGrid, viewKeys, waterfallTotals } from '../lib/edge';
import { readSelections, writeSelections, type Selections } from '../lib/urlState';
import { feeModelLabel, friendlyReportText, horizonLabel, pairColor, pairExplanation, pairLabel, sizeLabel, viewLabel } from '../copy/labels';

export function EdgeLab({ data }: { data: Exports }) {
  const rows = data.backtest.summaries;
  const pairs = useMemo(() => [...new Set(rows.map(row => row.pair))], [rows]);
  const models = useMemo(() => [...new Set(rows.map(row => row.brokerage_model))], [rows]);
  const grid = useMemo(() => [...new Set(rows.map(row => row.slippage_bps))].sort((a, b) => a - b), [rows]);
  const defaults = useMemo<Selections>(() => ({ pair: pairs.includes('GOLDPETAL/GOLDTEN') ? 'GOLDPETAL/GOLDTEN' : pairs[0] ?? '', view: viewKeys[0], horizon: 3, size: 1, model: models.includes('zerodha_style') ? 'zerodha_style' : models[0] ?? '', slippage: 0 }), [pairs, models]);
  const [selection, setSelection] = useState<Selections>(() => readSelections(window.location.hash.split('?').slice(1).join('?'), defaults, pairs, models, grid));
  useEffect(() => {
    const onChange = () => {
      setSelection(readSelections(window.location.hash.split('?').slice(1).join('?'), defaults, pairs, models, grid));
    };
    window.addEventListener('hashchange', onChange); return () => window.removeEventListener('hashchange', onChange);
  }, [defaults, grid, models, pairs]);
  const setField = <K extends keyof Selections>(key: K, value: Selections[K]) => {
    const next = { ...selection, [key]: value };
    if (key === 'slippage') next.slippage = snapToGrid(Number(value), grid);
    setSelection(next);
    const hashParts = window.location.hash.replace(/^#/, '').split('?');
    const query = writeSelections(next, hashParts.slice(1).join('?'));
    window.location.hash = `${hashParts[0] || '/lab'}?${query}`;
  };
  const chosen = rows.find(row => row.pair === selection.pair && row.view === selection.view && row.horizon === selection.horizon && row.size === selection.size && row.brokerage_model === selection.model && row.slippage_bps === selection.slippage);
  const zero = rows.find(row => row.pair === selection.pair && row.view === selection.view && row.horizon === selection.horizon && row.size === selection.size && row.brokerage_model === selection.model && row.slippage_bps === 0);
  const waterfallParts = chosen && zero ? waterfallTotals(chosen, zero) : null;
  const line = useMemo(() => rows.filter(row => row.pair === selection.pair && row.view === selection.view && row.horizon === selection.horizon && row.size === selection.size && row.brokerage_model === selection.model).sort((a, b) => a.slippage_bps - b.slippage_bps), [rows, selection]);
  const sizeRows = [1, 5, 20].map(size => rows.find(row => row.pair === selection.pair && row.view === selection.view && row.horizon === selection.horizon && row.size === size && row.brokerage_model === selection.model && row.slippage_bps === selection.slippage)).filter((row): row is NonNullable<typeof row> => Boolean(row));
  const placebo = data.backtest.placebo_report_rows[selection.view]?.[selection.pair] ?? [];
  if (!pairs.length || !models.length || !grid.length) return <main className="content"><EmptyState label="edge survival selections" /></main>;
  return <main className="content">
    <section className="page-intro"><div><p className="eyebrow">The Sentinel · research lab</p><h1>Does it survive the toll?</h1><p>Compare exported results after fees and slippage. Every number comes from a backtest cell.</p></div><span className="primary-config">Headline fee model: {feeModelLabel('zerodha_style')}</span></section>
    <section className="controls-panel panel" aria-label="Analysis controls">
      <label>Contract pair<select value={selection.pair} onChange={e => setField('pair', e.target.value)}>{pairs.map(pair => <option value={pair} key={pair}>{pairLabel(pair)}</option>)}</select><small>{pairExplanation(selection.pair)}</small></label>
      <label>Period<select value={selection.view} onChange={e => setField('view', e.target.value as Selections['view'])}>{viewKeys.map(view => <option value={view} key={view}>{viewLabel(view)}</option>)}</select><small>Choose the months included in the exported results.</small></label>
      <label>Holding period<select value={selection.horizon} onChange={e => setField('horizon', Number(e.target.value))}>{[1, 3, 5].map(h => <option key={h} value={h}>{horizonLabel(h)}</option>)}</select><small>How many sessions the example holds.</small></label>
      <label>Lot units<select value={selection.size} onChange={e => setField('size', Number(e.target.value))}>{[1, 5, 20].map(size => <option key={size} value={size}>{sizeLabel(size)}</option>)}</select><small>Use one of the reported position sizes.</small></label>
      <label>Fee model<select value={selection.model} onChange={e => setField('model', e.target.value)}>{models.map(model => <option key={model} value={model}>{feeModelLabel(model)}</option>)}</select><small>Fee assumptions are shown in plain language.</small></label>
      <label className="slippage-control">Slippage <strong>{formatBps(selection.slippage)}</strong><input aria-label="Slippage in basis points" type="range" min={0} max={grid.length - 1} step={1} value={Math.max(0, grid.indexOf(selection.slippage))} onChange={e => setField('slippage', grid[Number(e.target.value)]!)} /><span className="range-values">{grid.map(item => <i key={item}>{formatBps(item)}</i>)}</span><small>Snaps to an exported step; no intermediate result is calculated.</small></label>
    </section>
    {!chosen || !zero ? <EmptyState label="results for this selection" /> : <>
      <div className="selection-summary"><span className="pair-dot" style={{ background: pairColor(selection.pair) }} /><b>{pairLabel(selection.pair)}</b><span>{viewLabel(selection.view)}</span><span>{horizonLabel(selection.horizon)}</span><span>{sizeLabel(selection.size)}</span><span>{formatBps(selection.slippage)}</span></div>
      <section className="lab-grid">
        {waterfallParts && <ChartCard title="Where the edge goes" summary={`Exported total amounts for ${numberIN.format(chosen.trades)} trades; fees and slippage are shown as deductions.`}
          option={waterfallOption(waterfallParts.gross, waterfallParts.fees, waterfallParts.slippageCost, waterfallParts.net)}
          headers={['Step', 'Rs']} rows={[["Gross", formatRupees(waterfallParts.gross)], ['Fees', `−${formatRupees(waterfallParts.fees)}`], ['Slippage cost', `−${formatRupees(waterfallParts.slippageCost)}`], ['Net', formatRupees(waterfallParts.net)]]} />}
        <ChartCard title="Net across slippage assumptions" summary={`Exported net total across the available grid: ${line.map(row => `${formatBps(row.slippage_bps)} ${formatRupees(row.net)}`).join('; ')}.`}
          option={lineOption(line, selection.slippage)} headers={['Slippage', 'Net (Rs)', 'Selected']} rows={line.map(row => [formatBps(row.slippage_bps), formatRupees(row.net), row.slippage_bps === selection.slippage ? 'Selected' : ''])} />
      </section>
      <section className="metrics-grid" aria-label="Selected backtest metrics">
        <Metric label="Trades" value={numberIN.format(chosen.trades)} /><Metric label="Skipped" value={numberIN.format(chosen.skipped)} /><Metric label="Ignored overlaps" value={numberIN.format(chosen.ignored_overlaps)} />
        <Metric label="Win rate" value={formatPercent(chosen.win_rate)} /><Metric label="Max drawdown" value={formatRupees(chosen.max_drawdown)} />
        <div className="metric-card"><span>Break-even slippage</span><b>{chosen.breakeven_bps === null ? 'Not reached' : formatBps(chosen.breakeven_bps)}</b><small>{chosen.breakeven_bps !== null && chosen.breakeven_bps < 0 ? 'Negative means costs exceed gross even at zero slippage.' : 'Highest slippage level before net reaches zero, as exported.'}</small></div>
      </section>
      <section className="lab-grid lower-grid"><div className="panel placebo-panel"><div className="panel-heading"><div><p className="eyebrow">Reference only</p><h3>Placebo checks</h3></div><span className="static-badge">Headline comparison</span></div><p className="chart-summary">The export includes placebo results for the three-session hold, one lot unit, Zerodha-style fees, and no slippage. They do not vary with these controls.</p><ul>{placebo.map(text => <li key={text}>{friendlyReportText(text)}</li>)}</ul></div>
        <div className="panel size-panel"><p className="eyebrow">Lot-unit comparison</p><h3>Same assumptions, different size</h3><div className="table-wrap"><table><thead><tr><th>Lot units</th><th>Trades</th><th>Gross</th><th>Fees</th><th>Net</th></tr></thead><tbody>{sizeRows.map(row => <tr key={row.size}><td>{sizeLabel(row.size)}</td><td>{row.trades}</td><td>{formatRupees(row.gross)}</td><td>{formatRupees(row.fees)}</td><td className={row.net < 0 ? 'negative' : ''}>{formatRupees(row.net)}</td></tr>)}</tbody></table>{sizeRows.length === 0 && <p>No size comparison is included for this selection.</p>}</div></div></section>
    </>}
    <p className="lab-footnote">All amounts are rupees. Slippage is selected from the exported grid; the control never interpolates.</p>
  </main>;
}

function Metric({ label, value }: { label: string; value: string }) { return <div className="metric-card"><span>{label}</span><b>{value}</b></div>; }
function waterfallOption(gross: number, fees: number, slip: number, net: number): EChartsOption {
  const startFee = gross - fees;
  const afterSlip = startFee - slip;
  const muted = colorToken('--muted', '#657571'); const lineColor = colorToken('--line', '#e1e9e5'); const text = colorToken('--text', '#1a2826');
  const colors = [colorToken('--accent', '#1b7468'), colorToken('--fee', '#d98b46'), colorToken('--warning', '#a87927'), net < 0 ? colorToken('--negative', '#ad4f4c') : colorToken('--positive', '#21735d')];
  const segments = [[0, 0, gross, gross], [1, gross, startFee, -fees], [2, startFee, afterSlip, -slip], [3, 0, net, net]];
  return { animationDuration: 350, grid: { left: 62, right: 18, top: 36, bottom: 38, containLabel: true }, xAxis: { type: 'category', data: ['Gross', 'Fees', 'Slippage', 'Net'], axisLabel: { color: muted } }, yAxis: { type: 'value', name: 'Rupees total', axisLabel: { color: muted }, splitLine: { lineStyle: { color: lineColor } } },
    tooltip: { trigger: 'item', formatter: params => {
      const index = Number((params as { dataIndex?: number }).dataIndex ?? -1);
      return `${['Gross', 'Fees', 'Slippage cost', 'Net'][index] ?? 'Amount'}: ${formatRupees(Number(segments[index]?.[3] ?? 0))}`;
    } }, series: [{ type: 'custom', data: segments, encode: { x: 0, y: [1, 2] }, renderItem: (_params, api) => {
      const index = Number(api.value(0));
      const startPoint = api.coord([index, Number(api.value(1))]);
      const endPoint = api.coord([index, Number(api.value(2))]);
      const categorySize = api.size?.([1, 0]);
      const width = (Array.isArray(categorySize) ? categorySize[0] : categorySize ?? 40) * 0.5;
      const delta = Number(api.value(3));
      const top = Math.min(startPoint[1], endPoint[1]);
      const height = Math.max(Math.abs(startPoint[1] - endPoint[1]), 1);
      return { type: 'group', children: [
        { type: 'rect', shape: { x: startPoint[0] - width / 2, y: top, width, height }, style: { fill: colors[index] } },
        { type: 'text', style: { text: formatRupees(delta), x: startPoint[0], y: top - 7, fill: text, font: '11px system-ui', textAlign: 'center', textVerticalAlign: 'bottom' } },
      ] };
    } }],
  };
}
function lineOption(rows: Exports['backtest']['summaries'], selected: number): EChartsOption {
  const muted = colorToken('--muted', '#657571'); const lineColor = colorToken('--line', '#e1e9e5'); const accent = colorToken('--accent', '#1b7468');
  const pair = rows[0]?.pair ?? ''; const lineColorForPair = pairColor(pair);
  return { animationDuration: 300, grid: { left: 60, right: 18, top: 24, bottom: 40, containLabel: true }, xAxis: { type: 'category', name: 'Slippage (bps)', data: rows.map(row => formatBps(row.slippage_bps)), axisLabel: { color: muted } }, yAxis: { type: 'value', name: 'Net (rupees)', axisLabel: { color: muted }, splitLine: { lineStyle: { color: lineColor } } },
    tooltip: { trigger: 'axis', valueFormatter: v => formatRupees(Number(v)) }, series: [{ type: 'line', data: rows.map(row => ({ value: row.net, symbolSize: row.slippage_bps === selected ? 13 : 7, itemStyle: { color: row.slippage_bps === selected ? accent : lineColorForPair } })), smooth: false, lineStyle: { color: lineColorForPair, width: 3 }, markLine: { symbol: 'none', data: [{ yAxis: 0 }], lineStyle: { color: muted, type: 'dashed' }, label: { formatter: 'Zero' } } }] };
}
