import { type ReactNode, useState } from "react";

/** A section that readers can close from its heading. It starts open, so that nothing is hidden unasked. */
export function ClosableSection({ id, title, children }: { id: string; title: string; children: ReactNode }) {
  const [open, setOpen] = useState(true);
  return (
    <section aria-labelledby={`section-${id}`}>
      <h2 id={`section-${id}`}>
        <button type="button" className="toggle" aria-expanded={open} aria-controls={`content-${id}`} onClick={() => setOpen(!open)}>
          {title}
        </button>
      </h2>
      <div id={`content-${id}`} className="section-content" hidden={!open}>
        {children}
      </div>
    </section>
  );
}
