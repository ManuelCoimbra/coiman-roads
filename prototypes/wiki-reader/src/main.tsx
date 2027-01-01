import { StrictMode } from "react";
import { createRoot } from "react-dom/client";
import { App } from "./App";
import data from "./data/collection.json";
import { expandCollection, type StoredCollection } from "./model";
import "./styles.css";

// The content is checked when the application starts. See validateCollection.
const collection = expandCollection(data as unknown as StoredCollection);

createRoot(document.getElementById("root")!).render(
  <StrictMode>
    <App collection={collection} />
  </StrictMode>,
);
