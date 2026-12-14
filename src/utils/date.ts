/**
 * Dynamic date and year utilities for IPTV Nordic.
 * Automatically computes current year and dynamic dates so marketing copy,
 * benchmarks, copyright notices, and legal footers never go stale.
 */

export const currentYear: number = new Date().getFullYear();

export function getCurrentYear(): number {
  return new Date().getFullYear();
}

/**
 * Returns dynamic formatted legal revision string like "August 18, {currentYear}"
 */
export function getLegalLastRevised(baseMonthDay: string = "August 18"): string {
  return `${baseMonthDay}, ${new Date().getFullYear()}`;
}
