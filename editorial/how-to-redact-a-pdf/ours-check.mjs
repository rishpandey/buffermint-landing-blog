// What makes an ours.mjs run unusable for the results table: an error, not exactly the 6 visible copies boxed, or no
// output file. ours.mjs exits non-zero on any of these, so run.sh stops instead of publishing a table without our row.
export const EXPECTED_BOXES = 6;

export function oursProblem(log, outFileExists) {
  if (log.error) return `the tool run failed: ${log.error}`;
  if (log.boxes !== EXPECTED_BOXES) return `the tool found ${log.boxes} boxes, expected ${EXPECTED_BOXES}`;
  if (!outFileExists) return 'the tool wrote no redacted PDF';
  return '';
}
