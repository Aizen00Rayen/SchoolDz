/**
 * Long lists (students, payments, sessions) come one page at a time: `total`
 * is the real number of records and ?offset= fetches the older ones.
 */
import { api } from "./api";

/** The pages fetched so far as one response, each record once. A record added
 * while paging shifts the offsets, so the same row can arrive twice. */
export function mergePages(pages) {
  if (!pages?.length) return undefined;
  const seen = new Set();
  const items = [];
  for (const page of pages) {
    for (const item of page?.items || []) {
      if (item.id != null && seen.has(item.id)) continue;
      seen.add(item.id);
      items.push(item);
    }
  }
  return { ...pages[pages.length - 1], items };
}

/** The offset of the next page, or undefined when everything is loaded. */
export function nextOffset(lastPage, pages) {
  if (!lastPage?.items?.length) return undefined;
  const loaded = pages.reduce((n, page) => n + (page?.items?.length || 0), 0);
  return loaded < (lastPage.total ?? 0) ? loaded : undefined;
}

/** Every record of a paged list, for screens that need the whole of it. */
export async function fetchAllPages(endpoint) {
  const pages = [];
  let offset = 0;
  while (offset !== undefined) {
    const { data } = await api.get(endpoint, offset ? { params: { offset } } : undefined);
    pages.push(data);
    offset = nextOffset(data, pages);
  }
  return mergePages(pages);
}
