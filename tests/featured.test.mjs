// Featured posts (task t-20261201-landing-featured-posts): one front-matter field, `featured: true`, drives every
// featured list (listeners/FeaturedPosts.php: newest first, at most `featured_posts_count`). The /articles page and
// featured.json must show exactly that list, no 2021 post may be featured, every featured post must meet today's
// editorial bar (a `## Sources` section), and the list must not go stale: the test fails once every featured post
// is more than 12 months old.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { existsSync, readFileSync, readdirSync } from 'node:fs';
import { spawnSync } from 'node:child_process';
import { join } from 'node:path';
import { build, parsePost, root } from './helpers.mjs';

const POSTS = join(root, 'source/_posts');
const day = (v) => String(v ?? '').slice(0, 10);

const config = readFileSync(join(root, 'config.php'), 'utf8');
const CAP = Number(config.match(/'featured_posts_count'\s*=>\s*(\d+)/)[1]);

const posts = readdirSync(POSTS)
  .filter((f) => f.endsWith('.md'))
  .map((f) => ({ slug: f.replace(/\.blade\.md$|\.md$/, ''), ...parsePost(readFileSync(join(POSTS, f), 'utf8'), f) }))
  .filter(({ meta }) => meta.published !== 'false');

const isFeatured = ({ meta }) => meta.featured === 'true';
// the same rule as FeaturedPosts::pick: featured, newest first, capped
export const pick = (list, cap) =>
  list.filter(isFeatured).sort((a, b) => day(b.meta.date).localeCompare(day(a.meta.date))).slice(0, cap);

// stale = no featured post published (or refreshed with `updated:`) in the 12 months before `now`
export function isStale(list, now = new Date()) {
  const cutoff = new Date(now);
  cutoff.setUTCFullYear(cutoff.getUTCFullYear() - 1);
  const floor = cutoff.toISOString().slice(0, 10);
  return !list.some((p) => [day(p.meta.date), day(p.meta.updated)].some((d) => d && d >= floor));
}

const expected = pick(posts, CAP).map((p) => p.slug);
const slugOf = (url) => url.replace(/\/+$/, '').split('/').pop();

test('the featured list is not empty and within the cap', () => {
  assert.ok(CAP > 0 && CAP <= 9, `featured_posts_count is ${CAP}`);
  assert.ok(expected.length > 0, 'at least one post has featured: true');
  assert.ok(expected.length <= CAP);
});

test('featured posts are current: not every featured post is older than 12 months', () => {
  assert.equal(isStale(pick(posts, CAP)), false, `featured: ${expected.join(', ')}`);
});

test('isStale flags a list whose newest post is over a year old, and passes a recent or refreshed one', () => {
  const post = (date, updated) => ({ meta: { date, updated } });
  const now = new Date('2026-12-01T00:00:00Z');
  assert.equal(isStale([post('2021-08-26'), post('2025-11-30')], now), true);
  assert.equal(isStale([post('2021-08-26'), post('2025-12-01')], now), false);
  assert.equal(isStale([post('2021-08-26', '2026-06-01')], now), false);
  assert.equal(isStale([], now), true);
});

test('no 2021 post is featured, and every featured post has a Sources section', () => {
  for (const p of posts.filter(isFeatured)) {
    assert.ok(day(p.meta.date) >= '2026-01-01' || p.meta.updated, `${p.slug} (${day(p.meta.date)}) is old`);
    assert.match(p.body, /^##[ \t]+Sources[ \t]*$/m, `${p.slug} has ## Sources`);
  }
});

test('one field: no post or listener uses is_featured, and featured: is only ever true', () => {
  for (const p of posts) {
    assert.equal(p.meta.is_featured, undefined, p.slug);
    // PHP treats any non-empty string as on ("false" in quotes, "no"), so only `featured: true` is allowed: drop the line to un-feature
    if (p.meta.featured !== undefined) assert.equal(p.meta.featured, 'true', `${p.slug}: featured: ${p.meta.featured}`);
  }
  for (const f of ['listeners/GenerateIndex.php', 'source/articles.blade.php', 'source/_layouts/category-page.blade.php']) {
    assert.doesNotMatch(readFileSync(join(root, f), 'utf8'), /is_featured/, f);
  }
});

test('featured.json is the featured list, newest first, each with a description', () => {
  const feed = JSON.parse(readFileSync(join(build, 'featured.json'), 'utf8'));
  assert.deepEqual(feed.map((p) => slugOf(p.link)), expected);
  for (const p of feed) assert.ok(p.excerpt && p.excerpt.length > 40, `${p.link}: excerpt (or seo_description)`);
});

test('/articles shows the featured list, newest first, and not again under Recent', () => {
  const html = readFileSync(join(build, 'articles/index.html'), 'utf8');
  const shown = [...html.matchAll(/<a class="col-12 col-md-6 feature-cover[^"]*" href="([^"]+)"/g)].map((m) => slugOf(m[1]));
  assert.deepEqual(shown, expected);
  const recent = html.slice(html.indexOf('Recent Articles'));
  for (const slug of expected) assert.ok(!recent.includes(`/articles/${slug}"`), `${slug} not repeated under Recent`);
});

test('/articles links every published post (featured, Recent cards or the list below), so un-featured older posts stay reachable', () => {
  const html = readFileSync(join(build, 'articles/index.html'), 'utf8');
  for (const p of posts) assert.ok(html.includes(`/articles/${p.slug}"`), `${p.slug} linked from /articles`);
});

test('a featured post past the cap falls back to Recent (newest featured first)', () => {
  const list = ['2026-10-01', '2026-11-01', '2026-09-01'].map((date, i) => ({ slug: `p${i}`, meta: { date, featured: 'true' } }));
  assert.deepEqual(pick(list, 2).map((p) => p.slug), ['p1', 'p0']);
});

test('featured cards render at desktop and phone size', { timeout: 10 * 60 * 1000 }, () => {
  const e2e = join(root, 'tests/e2e/featured.e2e.mjs'), lock = join(root, '../bin/one-chrome');
  const [cmd, args] = existsSync(lock) ? [lock, [process.execPath, e2e]] : [process.execPath, [e2e]];
  const r = spawnSync(cmd, args, { cwd: root, encoding: 'utf8', timeout: 9 * 60 * 1000 });
  assert.equal(r.status, 0, r.stdout + r.stderr);
});
