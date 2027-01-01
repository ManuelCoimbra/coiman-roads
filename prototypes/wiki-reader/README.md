# Wiki Reader Prototype

**Experimental. All content is made up.** This is a local test of ideas, not a CMR product, a release or a base for one. Its purpose, scope and pass criteria are in the [approved brief](../../docs/planning/wiki-prototype-brief.md).

## Run it

Run these commands from the repository root. The first one is needed only once, and it downloads the packages.

```powershell
npm --prefix prototypes/wiki-reader ci
```

```powershell
npm --prefix prototypes/wiki-reader run build
```

```powershell
npm --prefix prototypes/wiki-reader run preview
```

Then open `http://127.0.0.1:4173`. Press `Ctrl+C` to stop. To run the tests:

```powershell
npm --prefix prototypes/wiki-reader test
```

## Second version

The project owner reviewed the first version on 1 January 2027, asked for a better one and named four Wikipedia articles as references: [Roma-Areeiro station](https://pt.wikipedia.org/wiki/Esta%C3%A7%C3%A3o_Ferrovi%C3%A1ria_de_Roma-Areeiro), [A2](https://pt.wikipedia.org/wiki/A2_(autoestrada)), [A38](https://pt.wikipedia.org/wiki/A38_(autoestrada)) and [Almada](https://pt.wikipedia.org/wiki/Almada). Only ideas about structure were used. No text, image or data was copied.

| Idea | Reference | In the prototype |
|---|---|---|
| Facts at a glance beside the text | All four | Key facts, with a source for each value |
| A short introduction with links in the text | All four | Introduction with linked articles |
| Exits in order, with distance, joined roads, tolls and exits that never opened | A2 and A38 | A list of exits drawn along the road |
| Neighbouring stations on coloured lines | Roma-Areeiro | Trains drawn along each line, always with a code and words |
| History by period | Almada | A timeline |
| A notice about weak sources | A38 | A count of the statements with a source, above the article |

Three weaknesses in the references were avoided: different values for the same fact in the text and the fact box, meaning shown only by colour or symbol, and tables wider than the screen.

## Extension

The project owner then approved a fifth article about a town, one drawn picture for each article and one drawn map. See DEC-012 in the [decision log](../../docs/planning/decision-log.md).

- **Town:** the article has a population table. Each change is calculated from the numbers in the table and is never stored.
- **Pictures:** they are drawn in code. Each one names its creator and licence, and says that it is a drawing and not evidence.
- **Map:** one drawing serves all five articles. Each article marks its own subject and links to the others. Each kind of line has its own pattern and appears in the key.

After the next review, the empty gaps between sections became lines under the headings. Readers can close and open each section from its heading. Sections start open, and a link to a closed section opens it.

## Results on 1 January 2027

| ID | Criterion | Result | Evidence |
|---|---|---|---|
| C1 | Search to source and back | Passed | Tests and a keyboard-only check in the browser |
| C2 | Source or "No source" on every claim | Passed | Tests on all five articles. One shared source is shown once above the exits. |
| C3 | Compare versions, with the reason | Passed | Tests and browser check |
| C4 | Disputed claim | Passed | Tests and browser check |
| C5 | Search by name, alias and code | Passed | Tests with and without accents, and with no result |
| C6 | Shared fields plus own sections | Passed | Tests on all five kinds |
| C7 | Keyboard, accessibility and contrast | Passed | No violations on 13 pages. Lowest text contrast 5.3 to 1, on the map, where 4.5 is needed. No sideways scrolling at 320, 768, 1,280 and 1,600 pixels. |
| C8 | No contact with other computers | Passed | The browser loaded only the prototype's own files. The first version blocked two test requests to another address, and the policy has not changed. |
| C9 | Experimental label on every page | Passed | Tests on 13 pages |
| C10 | Description, credit and "drawing" label on every picture and the map | Passed | Tests on all five articles |
| C11 | The map marks the subject and links to the others, also on a phone | Passed | Tests, and a keyboard check in the browser at 320 pixels |

The owner reviewed the prototype on 1 January 2027, asked for three rounds of changes and then approved its publication. The owner did not confirm each criterion separately.

## Answers to the three questions

1. **Can readers see each source without clutter?** Yes, in articles of up to 20 statements. Each source is one small number, and its details open in place. Showing one shared source above a table removed seven repeated numbers. Longer articles were not tested.
2. **Does one model fit different kinds of article?** Yes. Exits, trains, key facts and timeline entries are all claims with the same sources, versions and disputes. Each kind adds only its own fields. Which fields should be required for each kind is still open.
3. **What is missing from the specifications?** See the findings below.

## Findings for the specifications

| ID | Finding | Affects |
|---|---|---|
| F1 | The place in a source, such as a page, belongs to each citation. One source supports many claims, each in a different place. | Wiki, section 3 |
| F2 | "Disputed" and "corrected" describe single claims. The specification lists states for the article only. | Wiki, sections 4 and 5 |
| F3 | The specification checks for missing citations, but does not say what readers see when a claim has no source. | Wiki, sections 3 and 8 |
| F4 | People search by road and station codes, with and without spaces. Codes are identifiers and not names, so search must cover both. | Wiki, section 3.2, and Data Foundation |
| F5 | This version stores only the changes of each version and rebuilds the rest. It works here, but the choice for CMR is undecided. | Data Foundation |
| F6 | The prototype shows the earlier wording beside a correction. Whether the Wiki should do this is an editorial decision. | Wiki, section 5 |
| F7 | An article's disputed status can contradict its claims. It should be calculated, or checked as it is here. | Wiki, section 4 |
| F8 | A fact shown in two places should be stored once. On the day of the review, the Almada article gave two different populations for 2021, one in the text and one in the fact box. | Wiki, section 2, and Data Foundation |
| F9 | Ordered lists, such as exits and neighbouring stations, need their own fields, with a source for each row. | Wiki, section 2, and Data Foundation |
| F10 | A picture needs its own creator, licence and description. Readers must also see whether it is evidence or only an illustration. | Wiki, sections 2 and 3 |
| F11 | A value calculated from sourced numbers, such as a change in population, should be marked as calculated or never be stored. | Wiki, section 3, and Data Foundation |

These are proposals. No specification has been changed.

## Limits

- The code labels are plain and are not drawings of official road signs, which need separate review.
- The map is a drawing. It says nothing about map data, map services or CMR Maps.
- Five short articles say nothing about real content, speed at scale, security or public readiness.
- It was not tested with a screen reader, in other browsers or with other people.
- The packages were not scanned for known vulnerabilities.
- The browser's own search on the page does not find text in a section that the reader has closed.
- The block on other computers applies to the built version, not to `npm run dev`.

## Clean-up and rollback

`node_modules/` and `dist/` can be recreated and are not stored in Git. To remove the prototype, delete this folder. Nothing else depends on it.

## Licence

The code is under [Apache-2.0](../../LICENSE). See [LICENSING.md](../../LICENSING.md).
