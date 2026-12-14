import { renderToStaticMarkup } from 'react-dom/server';
import { describe, expect, it } from 'vitest';
import { readFileSync } from 'node:fs';
import { BacktestSchema, AutopsySchema, ContractsSchema, EdgeSchema, FinalTestSchema, FindingsSchema, MetaSchema, PairSeriesSchema } from '../data/schemas';
import type { Exports } from '../data/useExports';
import { guides } from '../data/guides';
import { Home } from '../pages/Home';
import { GuidePage } from '../pages/GuidePage';
import { glossary } from './glossary';
import { feeModelLabels, horizonLabels, pairDetails, sizeLabels, viewLabels } from './labels';

const read = (file: string) => JSON.parse(readFileSync(`../site_data/${file}`, 'utf8')) as unknown;
const exportsData: Exports = {
  meta: MetaSchema.parse(read('meta.json')),
  findings: FindingsSchema.parse(read('findings.json')),
  backtest: BacktestSchema.parse(read('backtest.json')),
  edge: EdgeSchema.parse(read('edge_survival.json')),
  finalTest: FinalTestSchema.parse(read('final_test.json')),
  contracts: ContractsSchema.parse(read('contracts.json')),
  autopsy: AutopsySchema.parse(read('autopsy.json')),
  observations: PairSeriesSchema.parse(read('pairs/GOLDPETAL_GOLDTEN.json')),
};

describe('plain-language export labels', () => {
  it('maps every supported raw export label in one copy module', () => {
    expect(viewLabels).toEqual({
      'COMBINED (HEADLINE)': 'All three months', SEPTEMBER: 'September', 'OCTOBER-NOVEMBER': 'October–November',
    });
    expect(pairDetails['GOLDPETAL/GOLDTEN']).toMatchObject({ label: 'Petal vs Ten' });
    expect(pairDetails['GOLDPETAL/GOLDTEN'].explanation).toMatch(/1 g.*10 g.*999 purity.*same expiry month/);
    expect(pairDetails['GOLDGUINEA/GOLDTEN']).toMatchObject({ label: 'Guinea vs Ten' });
    expect(pairDetails['GOLDGUINEA/GOLDTEN'].explanation).toMatch(/8 g.*10 g.*999 purity.*same expiry month/);
    expect(feeModelLabels).toEqual({
      flat_20: 'Flat ₹20 per order',
      zerodha_style: 'Zerodha-style (₹20 or 0.03%, whichever is lower)',
      upstox_style: 'Upstox-style (₹20 or 0.05%, whichever is lower)',
      ats_style: 'ATS-style (0.01% of trade value)',
    });
    expect(Object.values(horizonLabels)).toEqual(['hold for 1 session', 'hold for 3 sessions', 'hold for 5 sessions']);
    expect(Object.values(sizeLabels)).toEqual(['1 lot unit', '5 lot units', '20 lot units']);
  });

  it('renders the seven guide routes in the requested stack order', () => {
    expect(guides.map(guide => guide.slug)).toEqual([
      'lookout', 'observer', 'sun-chaser', 'night-archivist', 'breeze', 'wanderer', 'sentinel',
    ]);
    for (const guide of guides) {
      const markup = renderToStaticMarkup(<GuidePage guide={guide} data={exportsData} onSentinelBoop={() => undefined}/>);
      expect(markup).toContain(guide.section);
      expect(markup).toContain('Try an example');
    }
  });

  it('never renders raw export labels outside the collapsed Lab notes', () => {
    const rawLabels = ['COMBINED (HEADLINE)', 'SEPTEMBER', 'OCTOBER-NOVEMBER', 'flat_20', 'zerodha_style',
      'upstox_style', 'ats_style', 'GOLDPETAL/GOLDTEN', 'GOLDGUINEA/GOLDTEN'];
    const pages = [renderToStaticMarkup(<Home data={exportsData} onBoop={() => undefined}/>),
      ...guides.map(guide => renderToStaticMarkup(<GuidePage guide={guide} data={exportsData} onSentinelBoop={() => undefined}/>))];
    for (const markup of pages) {
      const doc = new DOMParser().parseFromString(markup, 'text/html');
      doc.querySelectorAll('details').forEach(element => element.remove());
      const text = doc.body.textContent ?? '';
      for (const raw of rawLabels) expect(text).not.toContain(raw);
      expect(text).not.toMatch(/\b(PASS|FAIL|sealed|marker|hash|EXPORT GAP|variant 2)\b/i);
    }
  });

  it('honours reduced motion in the global motion styles', () => {
    const styles = readFileSync('src/styles.css', 'utf8');
    expect(styles).toContain('[data-motion="off"]');
    expect(styles).toContain('@media (prefers-reduced-motion: reduce)');
  });

  it('keeps headline values aligned with the primary backtest cells', () => {
    const expected = {
      'GOLDPETAL/GOLDTEN': [21, 662, 3018.7989, -2356.7989],
      'GOLDGUINEA/GOLDTEN': [23, 3596, 6767.7239, -3171.7239],
    } as const;
    for (const finding of exportsData.findings.headline_template) {
      const cell = exportsData.backtest.summaries.find(row => row.pair === finding.pair && row.view === finding.config.view &&
        row.horizon === finding.config.horizon && row.size === finding.config.size && row.brokerage_model === finding.config.model &&
        row.slippage_bps === finding.config.slippage_bps);
      expect(cell).toBeDefined();
      expect(Math.abs(finding.gross - expected[finding.pair as keyof typeof expected][1])).toBeLessThan(1e-4);
      expect(Math.abs(finding.fees - expected[finding.pair as keyof typeof expected][2])).toBeLessThan(1e-4);
      expect(Math.abs(finding.net - expected[finding.pair as keyof typeof expected][3])).toBeLessThan(1e-4);
      expect(finding.trades).toBe(expected[finding.pair as keyof typeof expected][0]);
      expect(cell!.gross).toBe(finding.gross); expect(cell!.fees).toBe(finding.fees); expect(cell!.net).toBe(finding.net);
    }
  });

  it('has a definition for every requested glossary term', () => {
    expect(Object.keys(glossary)).toEqual(expect.arrayContaining([
      'MCX', 'futures contract', 'expiry', 'lot', 'purity (995/999)', 'gap (R)', 'z-score', 'flag',
      'delivery window', 'slippage', 'brokerage', 'basis points',
    ]));
  });
});
