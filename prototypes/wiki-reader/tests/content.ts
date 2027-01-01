import data from "../src/data/collection.json";
import { type Claim, type Collection, expandCollection, type StoredCollection } from "../src/model";

export const stored = (): StoredCollection => structuredClone(data) as unknown as StoredCollection;

/** A fresh copy for each call, so that one test cannot change the content of another. */
export const content = (): Collection => structuredClone(expandCollection(stored()));

export const claimOf = (collection: Collection, article: number, version: number, id: string): Claim =>
  collection.articles[article].revisions[version - 1].claims.find((claim) => claim.id === id)!;
