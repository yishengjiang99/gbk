// Auto-advance for the feed view: when a song ends (or Media Session next/previous), move through the current list.
// At the end of the loaded list, fetch the next cursor page; when there are no more pages, wrap to the first song.
// Pure decision logic, so it is unit-testable without a DOM.

export type Advance =
  | { kind: "index"; index: number }
  | { kind: "loadMore" }
  | { kind: "none" };

/** Where to go from index in dir (+1 next, -1 previous). length = loaded songs, hasMore = a next cursor exists. */
export function advanceTarget(index: number, length: number, hasMore: boolean, dir: 1 | -1): Advance {
  if (length <= 0) return { kind: "none" };
  if (dir === 1) {
    if (index + 1 < length) return { kind: "index", index: index + 1 };
    if (hasMore) return { kind: "loadMore" };
    return { kind: "index", index: 0 }; // wrap
  }
  if (index - 1 >= 0) return { kind: "index", index: index - 1 };
  return { kind: "index", index: length - 1 }; // wrap to the last loaded song
}

/** After a "loadMore" fetch: the first appended song (oldLength), or wrap to 0 if nothing new arrived. */
export function afterLoadMore(oldLength: number, newLength: number): number {
  return newLength > oldLength ? oldLength : 0;
}
