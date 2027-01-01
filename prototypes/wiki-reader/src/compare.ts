import type { Claim, Revision } from "./model";

export interface Change {
  type: "added" | "removed" | "changed";
  claimId: string;
  section: string;
  before?: Claim;
  after?: Claim;
}

/** Compares the whole claim, so a changed source or state counts as well as changed wording. */
export function compareRevisions(from: Revision, to: Revision): Change[] {
  const before = new Map(from.claims.map((claim) => [claim.id, claim]));
  const after = new Map(to.claims.map((claim) => [claim.id, claim]));
  const changes: Change[] = [];
  for (const [claimId, claim] of after) {
    const earlier = before.get(claimId);
    if (!earlier) changes.push({ type: "added", claimId, section: claim.section, after: claim });
    else if (JSON.stringify(earlier) !== JSON.stringify(claim)) {
      changes.push({ type: "changed", claimId, section: claim.section, before: earlier, after: claim });
    }
  }
  for (const [claimId, claim] of before) {
    if (!after.has(claimId)) changes.push({ type: "removed", claimId, section: claim.section, before: claim });
  }
  return changes;
}

export interface Part {
  text: string;
  type: "same" | "removed" | "added";
}

/** Word-level difference based on the longest common sequence of words. */
export function compareWords(before: string, after: string): Part[] {
  const a = before.split(" ");
  const b = after.split(" ");
  const length = Array.from({ length: a.length + 1 }, () => new Array<number>(b.length + 1).fill(0));
  for (let i = a.length - 1; i >= 0; i--) {
    for (let j = b.length - 1; j >= 0; j--) {
      length[i][j] = a[i] === b[j] ? length[i + 1][j + 1] + 1 : Math.max(length[i + 1][j], length[i][j + 1]);
    }
  }
  const parts: Part[] = [];
  const push = (type: Part["type"], word: string) => {
    const last = parts[parts.length - 1];
    if (last?.type === type) last.text += ` ${word}`;
    else parts.push({ type, text: word });
  };
  let i = 0;
  let j = 0;
  while (i < a.length || j < b.length) {
    if (i < a.length && j < b.length && a[i] === b[j]) {
      push("same", a[i]);
      i++;
      j++;
    } else if (j >= b.length || (i < a.length && length[i + 1][j] >= length[i][j + 1])) push("removed", a[i++]);
    else push("added", b[j++]);
  }
  return parts;
}
