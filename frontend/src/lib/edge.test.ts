import { describe, expect, it } from 'vitest';
import { readFileSync } from 'node:fs';
import { BacktestSchema, ContractsSchema, EdgeSchema, FinalTestSchema, FindingsSchema, MetaSchema } from '../data/schemas';
import { formatBps, formatPercent, formatRupees } from './format';
import { snapToGrid, waterfallTotals, viewKeys } from './edge';
import { readSelections, writeSelections, type Selections } from './urlState';

const exported = (name: string) => JSON.parse(readFileSync(`../site_data/${name}`, 'utf8')) as unknown;

describe('public export schemas', () => {
  it('accepts all real JSON exports used by the frontend', () => {
    expect(MetaSchema.parse(exported('meta.json')).mode).toBe('public');
    expect(FindingsSchema.parse(exported('findings.json')).headline_template.length).toBeGreaterThan(0);
    expect(BacktestSchema.parse(exported('backtest.json')).summaries.length).toBeGreaterThan(0);
    expect(EdgeSchema.parse(exported('edge_survival.json')).per_pair_view.length).toBeGreaterThan(0);
    expect(FinalTestSchema.parse(exported('final_test.json')).trades).toBeTypeOf('number');
    expect(Object.keys(ContractsSchema.parse(exported('contracts.json')).contracts)).toHaveLength(5);
  });
});

describe('exported edge display helpers', () => {
  it('waterfall deductions add back to exported net across selections', () => {
    const backtest = BacktestSchema.parse(exported('backtest.json'));
    const rows = backtest.summaries.filter(item => item.size === 1 && item.brokerage_model === 'zerodha_style' && item.view === 'COMBINED (HEADLINE)');
    for (const chosen of rows.filter(item => item.slippage_bps > 0)) {
      const zero = rows.find(item => item.pair === chosen.pair && item.horizon === chosen.horizon && item.slippage_bps === 0)!;
      const parts = waterfallTotals(chosen, zero);
      expect(parts.gross - parts.fees - parts.slippageCost).toBeCloseTo(parts.net, 8);
    }
  });
  it('snaps to an available exported grid value without interpolation', () => {
    const values = [0, 2, 5, 10];
    expect(snapToGrid(3.8, values)).toBe(5);
    expect(snapToGrid(4, values)).toBe(5);
    expect(values).toContain(snapToGrid(3.8, values));
  });
});

describe('formatters and shareable selections', () => {
  it('formats rupees, percentages, and basis points for en-IN readers', () => {
    expect(formatRupees(123456.78)).toBe('₹1,23,456.78');
    expect(formatPercent(0.0125)).toBe('1.25%');
    expect(formatBps(2)).toBe('2 bps');
  });
  it('round trips all lab selections through query parameters', () => {
    const selected: Selections = { pair: 'GOLDPETAL/GOLDTEN', view: viewKeys[1], horizon: 5, size: 20, model: 'ats_style', slippage: 5 };
    const encoded = writeSelections(selected, 'keep=1');
    const decoded = readSelections(`?${encoded}`, { pair: '', view: viewKeys[0], horizon: 3, size: 1, model: 'zerodha_style', slippage: 0 },
      ['GOLDPETAL/GOLDTEN', 'GOLDGUINEA/GOLDTEN'], ['ats_style', 'zerodha_style'], [0, 2, 5, 10]);
    expect(decoded).toEqual(selected);
  });
});
