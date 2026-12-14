export const glossary = {
  MCX: 'Multi Commodity Exchange of India, where these gold futures contracts are traded.',
  'futures contract': 'An agreement to trade a set amount of a commodity for a stated expiry month.',
  expiry: 'The month when a futures contract ends and its terms are settled.',
  lot: 'The fixed contract quantity. Here, the lot size is measured in grams.',
  'purity (995/999)': 'The stated fineness of the gold contract: 995 or 999 parts per thousand.',
  'gap (R)': 'The relative difference between two contract prices, expressed as a ratio.',
  'z-score': 'A measure of how far a value is from its recent average, in standard deviations.',
  flag: 'A rule-based marker for a gap that crosses the configured threshold.',
  'delivery window': 'The period near expiry when delivery-related rules may apply.',
  slippage: 'The difference between an assumed trade price and the price that could be obtained.',
  brokerage: 'The fee charged by a broker for an order or trade.',
  'basis points': 'A rate unit equal to one hundredth of one percent.',
} as const;

export type GlossaryKey = keyof typeof glossary;
