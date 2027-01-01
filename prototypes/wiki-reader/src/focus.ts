/** Moves keyboard focus and the view to a section, or to the page heading. A closed section opens first. */
export function focusHeading(id?: string): void {
  const heading = (id && document.getElementById(`section-${id}`)) || document.querySelector<HTMLElement>("main h1");
  if (!heading) return;
  const toggle = heading.querySelector<HTMLElement>("button.toggle");
  if (toggle?.getAttribute("aria-expanded") === "false") toggle.click();
  (toggle ?? heading).focus({ preventScroll: true });
  if (heading.tagName === "H1") window.scrollTo(0, 0);
  else heading.scrollIntoView();
}
