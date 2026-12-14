export const viewLabels = {
  'COMBINED (HEADLINE)': 'All three months',
  SEPTEMBER: 'September',
  'OCTOBER-NOVEMBER': 'October–November',
} as const;

export const pairDetails = {
  'GOLDPETAL/GOLDTEN': {
    label: 'Petal vs Ten',
    explanation: 'One contract represents 1 g and the other 10 g; both are 999 purity and use the same expiry month.',
    color: '#276e73',
  },
  'GOLDGUINEA/GOLDTEN': {
    label: 'Guinea vs Ten',
    explanation: 'One contract represents 8 g and the other 10 g; both are 999 purity and use the same expiry month.',
    color: '#a45132',
  },
} as const;

export const feeModelLabels = {
  flat_20: 'Flat ₹20 per order',
  zerodha_style: 'Zerodha-style (₹20 or 0.03%, whichever is lower)',
  upstox_style: 'Upstox-style (₹20 or 0.05%, whichever is lower)',
  ats_style: 'ATS-style (0.01% of trade value)',
} as const;

export const horizonLabels = {
  1: 'hold for 1 session',
  3: 'hold for 3 sessions',
  5: 'hold for 5 sessions',
} as const;

export const sizeLabels = {
  1: '1 lot unit',
  5: '5 lot units',
  20: '20 lot units',
} as const;

export type PairKey = keyof typeof pairDetails;
export type FeeModelKey = keyof typeof feeModelLabels;
export type ViewKey = keyof typeof viewLabels;

export function pairLabel(raw: string): string {
  return pairDetails[raw as PairKey]?.label ?? raw.replace(/^GOLD/, '').replace('/GOLD', ' vs ').replaceAll('/', ' vs ');
}

export function pairExplanation(raw: string): string {
  return pairDetails[raw as PairKey]?.explanation ?? 'Contract details are not included in this export.';
}

export function pairColor(raw: string): string {
  return pairDetails[raw as PairKey]?.color ?? '#665d4e';
}

export function viewLabel(raw: string): string {
  return viewLabels[raw as ViewKey] ?? raw.toLowerCase().replaceAll('_', ' ');
}

export function feeModelLabel(raw: string): string {
  return feeModelLabels[raw as FeeModelKey] ?? raw.replaceAll('_', ' ');
}

export function horizonLabel(raw: number): string {
  return horizonLabels[raw as keyof typeof horizonLabels] ?? `hold for ${raw} sessions`;
}

export function sizeLabel(raw: number): string {
  return sizeLabels[raw as keyof typeof sizeLabels] ?? `${raw} lot units`;
}

const rawExportLabels = [
  ...Object.keys(viewLabels),
  ...Object.keys(feeModelLabels),
  ...Object.keys(pairDetails),
] as const;

/** Turn exported placebo report lines into readable copy without changing their values. */
export function friendlyReportText(raw: string): string {
  const labelsReplaced = rawExportLabels.reduce((text, label) => {
    if (label in pairDetails) return text.replaceAll(label, pairLabel(label));
    if (label in feeModelLabels) return text.replaceAll(label, feeModelLabel(label));
    return text.replaceAll(label, viewLabel(label));
  }, raw).replaceAll('brokerage_model', 'fee model').replaceAll('_', ' ');
  return labelsReplaced.replace(/\bh\s*=\s*(1|3|5)\b/gi, (_match, value: string) => horizonLabel(Number(value)))
    .replace(/\bsize\s*=\s*(1|5|20)\b/gi, (_match, value: string) => sizeLabel(Number(value)))
    .replace(/\bslippage_bps\b/gi, 'slippage');
}
