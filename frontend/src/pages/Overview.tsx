import type { CSSProperties } from 'react';
import type { EChartsOption } from 'echarts';
import { ChartCard } from '../components/ChartCard';
import { formatRupees } from '../lib/format';
import { feeModelLabel, horizonLabel, pairColor, pairExplanation, pairLabel, sizeLabel } from '../copy/labels';
import type { Exports } from '../data/useExports';

export function Overview({ data }: { data: Exports }) {
  const findings = data.findings.headline_template;
  return <div className="overview-results">
    <section className="verdict-card"><span className="eyebrow">The short answer</span><h3>The headline gaps did not cover the fees.</h3>
      <p>For the selected three-session view, estimated costs exceeded gross results for both pairs.</p>
      <span className="config-note">{horizonLabel(3)}, {sizeLabel(1)}, {feeModelLabel('zerodha_style')}, no slippage</span>
    </section>
    <div className="pair-grid">{findings.map(item => {
      const color = pairColor(item.pair);
      const labels = ['Gross edge', 'Fees', 'Net'];
      const values = [item.gross_per_trade ?? 0, item.fees_per_trade ?? 0, item.net_per_trade ?? 0];
      const option: EChartsOption = {
        animationDuration: 300,
        grid: { left: 56, right: 20, top: 24, bottom: 42, containLabel: true },
        xAxis: { type: 'category', data: labels },
        yAxis: { type: 'value', name: 'rupees per trade', axisLabel: { formatter: (value: number) => `₹${value}` } },
        tooltip: { trigger: 'axis', valueFormatter: value => formatRupees(Number(value)) },
        series: [{ type: 'bar', data: values.map((value, i) => ({ value,
          itemStyle: { color: i === 1 ? '#d99a00' : i === 2 ? '#23211d' : color },
        })), barWidth: 42, label: { show: true, position: 'top', formatter: params => formatRupees(Number(params.value)) } }],
      };
      return <article className="pair-card" key={item.pair} style={{ '--pair-color': color } as CSSProperties}>
        <div className="pair-title"><span className="pair-dot"/><h3>{pairLabel(item.pair)}</h3></div>
        <p>{pairExplanation(item.pair)}</p>
        <div className="metric-row">{labels.map((label, i) => <div className="metric" key={label}><span>{label}</span><b className={values[i]! < 0 ? 'negative' : ''}>{formatRupees(values[i]!)}</b></div>)}</div>
        <ChartCard title={`${pairLabel(item.pair)} · rupees per trade`} summary="Each bar uses a value from the exported headline. Net includes the selected costs."
          option={option} headers={['Measure', 'Rupees per trade']} rows={labels.map((label, i) => [label, formatRupees(values[i]!)])} height={320}/>
      </article>;
    })}</div>
  </div>;
}
