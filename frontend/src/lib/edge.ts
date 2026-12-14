import type { BacktestSummary } from '../data/schemas';

export function snapToGrid(value: number, grid: number[]): number {
  if (grid.length === 0) throw new Error('The export has no slippage grid.');
  return grid.reduce((nearest, item) => Math.abs(item - value) < Math.abs(nearest - value) ? item : nearest, grid[0]!);
}

export function waterfallTotals(row: BacktestSummary, zeroRow: BacktestSummary) {
  return { gross: row.gross, fees: row.fees, slippageCost: zeroRow.net - row.net, net: row.net };
}

import type { ViewKey } from '../copy/labels';
export const viewKeys: ViewKey[] = ['COMBINED (HEADLINE)', 'SEPTEMBER', 'OCTOBER-NOVEMBER'];
