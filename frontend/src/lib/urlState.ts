import { viewKeys } from './edge';
import type { ViewKey } from '../copy/labels';

export type Selections = { pair: string; view: ViewKey; horizon: number; size: number; model: string; slippage: number };
export function readSelections(search: string, defaults: Selections, pairs: string[], models: string[], grid: number[]): Selections {
  const query = new URLSearchParams(search);
  const pair = pairs.includes(query.get('pair') ?? '') ? query.get('pair')! : defaults.pair;
  const candidateView = query.get('view') as ViewKey | null;
  const view = candidateView && viewKeys.includes(candidateView) ? candidateView : defaults.view;
  const horizonValue = Number(query.get('h') ?? defaults.horizon);
  const sizeValue = Number(query.get('size') ?? defaults.size);
  const model = models.includes(query.get('model') ?? '') ? query.get('model')! : defaults.model;
  const slideValue = Number(query.get('slip') ?? defaults.slippage);
  return { pair, view, horizon: [1, 3, 5].includes(horizonValue) ? horizonValue : defaults.horizon,
    size: [1, 5, 20].includes(sizeValue) ? sizeValue : defaults.size, model, slippage: grid.includes(slideValue) ? slideValue : defaults.slippage };
}
export function writeSelections(selections: Selections, current: string): string {
  const query = new URLSearchParams(current);
  query.set('pair', selections.pair); query.set('view', selections.view); query.set('h', String(selections.horizon));
  query.set('size', String(selections.size)); query.set('model', selections.model); query.set('slip', String(selections.slippage));
  return query.toString();
}
