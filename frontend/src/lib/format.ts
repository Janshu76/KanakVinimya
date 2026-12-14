export const rupees = new Intl.NumberFormat('en-IN', { style: 'currency', currency: 'INR', maximumFractionDigits: 2 });
export const numberIN = new Intl.NumberFormat('en-IN', { maximumFractionDigits: 2 });
export function formatRupees(value: number): string { return rupees.format(value); }
export function formatPercent(value: number, fractionDigits = 2): string {
  return `${new Intl.NumberFormat('en-IN', { maximumFractionDigits: fractionDigits, minimumFractionDigits: fractionDigits }).format(value * 100)}%`;
}
export function formatBps(value: number): string { return `${numberIN.format(value)} bps`; }
export function colorToken(name: string, fallback: string): string {
  if (typeof document === 'undefined') return fallback;
  return getComputedStyle(document.documentElement).getPropertyValue(name).trim() || fallback;
}
