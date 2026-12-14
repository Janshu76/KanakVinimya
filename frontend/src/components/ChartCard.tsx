import { useState } from 'react';
import { Chart } from './Chart';
import type { EChartsOption } from 'echarts';

export function ChartCard({ title, summary, option, headers, rows, height }: {
  title: string; summary: string; option: EChartsOption; headers: string[]; rows: (string | number)[][]; height?: number;
}) {
  const [table, setTable] = useState(false);
  return <section className="panel chart-card">
    <div className="panel-heading"><div><p className="eyebrow">Chart</p><h3>{title}</h3></div>
      <button className="quiet-button" type="button" aria-pressed={table} onClick={() => setTable(!table)}>{table ? 'View chart' : 'View as table'}</button></div>
    <p className="chart-summary">{summary}</p>
    {table ? <div className="table-wrap"><table><thead><tr>{headers.map(h => <th key={h}>{h}</th>)}</tr></thead>
      <tbody>{rows.map((row, i) => <tr key={i}>{row.map((cell, j) => <td key={j}>{cell}</td>)}</tr>)}</tbody></table></div>
      : <div className="chart-frame"><Chart option={option} label={`${title}. ${summary}`} height={Math.max(320, height ?? 320)} /></div>}
  </section>;
}
