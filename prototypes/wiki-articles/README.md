# Second Wiki Prototype: Article Pages and Search

**Experimental. All content is made up.** This is a local test of ideas, not a CMR product, a release or a base for one. Its purpose, scope and pass criteria are in the [approved brief](../../docs/planning/27-13-prototype-brief.md) (DEC-036). The search was added later, with its own [approved brief](../../docs/planning/27-14-search-brief.md) (DEC-037).

**Status:** built and tested by Claude Code, and reviewed by the project owner, on 1 and 2 January 2027. Milestones 27-13 and 27-14 are closed (DEC-039).

## Run it

Run these commands from the repository root. The first one is needed only once, and it downloads the packages.

```powershell
npm --prefix prototypes/wiki-articles ci
```

```powershell
npm --prefix prototypes/wiki-articles run build
```

```powershell
npm --prefix prototypes/wiki-articles run preview
```

Then open `http://127.0.0.1:4174`. Press `Ctrl+C` to stop. Stop it before you run the first command again, because Windows does not replace files that are in use. To run the tests:

```powershell
npm --prefix prototypes/wiki-articles test
```

## How it works

1. The content is in `src/content/`. `base.ts` has the approved examples from 27-07 and 27-08, in Portuguese. `extra.ts` adds a long article, a shared name, an overdue check and an article that needs correction.
2. `src/checks.ts` runs the checks K1 to K28. A "stop" result prevents the build.
3. `src/site.tsx` builds 34 complete pages with React. Only the search page has a script.
4. The build also writes `pesquisa.json`, a small file with names, codes, types, places and states. The script `src/search-page.ts` reads it, and `src/search.ts` finds the results in the reader's browser.

The build uses 1 January 2027 as today, so that the result is always the same.

**Origin of the content (CMR-0122):** CMR made it up for this test. Nothing was copied, and the real drafts were not read by the prototype. The colours and the heading font come from the first prototype.

## Results of 27-13 on 1 January 2027

These results are for the 32 pages that existed before the search was added. Afterwards, the article pages and their versions are exactly the same files. "Todas as coisas" and "Todos os nomes" have a new link and five new things with similar names.

| ID | Criterion | Result | Evidence |
|---|---|---|---|
| D1 | Readable without scripts | Passed | No page contains a script, and the page rules block them. Text, sources and links are in each file. |
| D2 | A changed statement changes everywhere | Passed | A test changes the length of a bridge and finds the new value on both pages that show it. |
| D3 | Required parts, or "Unknown" | Passed | Tests on all seven templates. The counts in the notices match the approved examples. |
| D4 | Long article | Passed | 62 statements, with a list of sections. No sideways scrolling at 320 and 1,280 pixels. |
| D5 | No dead end | Passed | Every link on 32 pages was followed. Things without an article are plain text, and the list says so. |
| D6 | Two things with one name | Passed | Tests and the owner's review |
| D7 | Every statement opens its source | Passed | Tests and the owner's review |
| D8 | Compare versions, with the reason | Passed | Tests and the owner's review |
| D9 | States in words | Passed | Tests and the owner's review |
| D10 | Good and bad examples | Passed | Nothing is reported for the good and the 7 borderline examples. All 41 bad ones are reported. |
| D11 | Keyboard, accessibility and large text | Passed | No problem found on 32 pages. Lowest text contrast 6.4 to 1, where 4.5 is needed. Text at 200% fits on the 10 pages measured. |
| D12 | Screen reader | Passed | Three recordings show tasks 1 to 5. Tasks 1 and 2 used another article. See the guide below. |
| D13 | No contact with other computers, and a label | Passed | The browser loaded only the page and its style file. Tests find the label on all 32 pages. |
| D14 | Known weaknesses in packages | Passed | `npm audit` found none in 90 packages. |

There are 218 automatic tests. Keyboard, contrast and large text were also checked in one browser.

**Problems found and repaired during the work**

- The first build was stopped by check K24. A statement without a source had entered a fact box.
- The experimental label was outside the regions that screen readers use.
- The focus did not move into an opened source, so a screen reader would not have read it.
- The population table was too wide on a small screen with doubled text.

## Answers to the four questions

1. **Can pages be built ahead of time and read without scripts?** Yes. All 32 pages are built in less than half a second. Opening a source in place also works without a script. This supports [ADR-0005](../../docs/architecture/adr-0005-article-pages.md) for a small number of pages.
2. **Do the templates, states and checks work together?** Yes, with the two gaps F12 and F13 below.
3. **Does a long article stay readable?** Yes, in the measurements and in the owner's review.
4. **Can people use it with a keyboard or a screen reader?** With a keyboard, yes. With the screen reader NVDA, the owner also opened a source, closed it and heard about the disputed year.

## Findings

The numbers continue from the [first prototype](../wiki-reader/README.md#findings-for-the-specifications).

| ID | Finding | Affects | Proposal |
|---|---|---|---|
| F12 | Two rules disagree. A statement that lost its source must stay visible with a notice (E10), but check K24 stops every article with such a statement. The notice could then never be built. | 27-08 and 27-09 | In an article that already needs correction, K24 gives a notice and does not stop. The prototype does this. **Accepted.** |
| F13 | A statement that never had a source must be hidden, and one that lost its source must be shown. Both have the word "Unverified". | 27-07 and 27-08 | Use the history to tell them apart, as the prototype does. **Accepted.** |
| F14 | When a shared statement is corrected, every page changes, but only one article gets a new version. Readers of the other article do not see it in the history. | 27-07, section 6 | **Decided:** every affected article gets a history entry. Test it in 27-15. |
| F15 | A list of changed statements in each version is not enough to show an old page exactly, because other articles can change the same statements. The prototype also stores the day of each change. | [ADR-0002](../../docs/architecture/adr-0002-version-storage.md) | **Decided:** also store the day of each change. Test it again in 27-15. |
| F16 | In the long list, the same source number appears in almost every row. E11 allows one source above the list, but then a row no longer shows its own place in the source. | 27-08 | Keep it. **Accepted.** |
| F17 | After a reader follows the link to a source, the small panel stays open until it is closed with `Esc` or a click. | Design | Keep it. **Accepted.** |

The owner decided on these findings in DEC-038. The [Wiki specification](../../docs/WIKI_EDITORIAL_AND_CONTENT_GOVERNANCE_SPECIFICATION.md#11-articles-of-the-first-wiki) has the changed rules.

## Search test (27-14)

Results on 1 January 2027:

| ID | Criterion | Result | Evidence |
|---|---|---|---|
| H1 | Searches written first | Passed | 52 searches in `tests/searches.ts`, written before the search code and not changed since. 15 expect no result or only a suggestion, and 6 expect a message. |
| H2 | The expected first result is first | Passed | All 52 give what was expected. There are no failures to list. |
| H3 | Two things with one name can be told apart | Passed | Tests and the owner's review. No two results of one search are the same. See F20 for a case that fails. |
| H4 | Clear messages with a next step | Passed | Tests and the owner's review: empty, unclear, very long and no result |
| H5 | Keyboard, screen reader and large text | Passed, without the suggestion | Keyboard works. No sideways scrolling at 320 pixels, also with text at 200%. Lowest text contrast 7.2 to 1. The automatic check finds no problem with results, a suggestion or a message on the page. NVDA said the number of results, and read the three results with their differences. The suggestion for a misspelt name was not heard. 27-16 tests it. |
| H6 | 95 of 100 searches under 50 milliseconds | Passed | See the next table. |
| H7 | Size of the search file | Recorded | See the next table. |
| H8 | No search is sent or stored | Passed | The browser loaded only the page, its style, the script and the search file. A test finds no code that stores or sends. |
| H9 | Without scripts | Passed | The page says why there is no search box, and links to all names. |

| Things | Search file | Compressed | Ready in the browser | 95% of searches, with results shown | Longest |
|---|---|---|---|---|---|
| 20 | 2 KB | 1 KB | 2 ms | 1.2 ms | 3.0 ms |
| 2,000 | 235 KB | 29 KB | 63 ms | 9.1 ms | 17.8 ms |
| 10,000 | 1,179 KB | 142 KB | 295 ms | 51.3 ms | 98.5 ms |

The times are for 400 generated searches on one laptop, in one browser. They leave out the pause of 250 milliseconds after the last letter. `npm --prefix prototypes/wiki-articles run measure` makes the generated names again and measures the search without a browser. There are 304 automatic tests in total.

**Answers to the three questions**

1. **Can a reader tell similar names apart?** Yes, in the tests and in the owner's review. Each result shows the type and the municipality, and also the state and the old name when they matter.
2. **Are simple rules enough for the pilot?** For these made-up names, yes. Answer to TD7, accepted in DEC-038: no search engine is needed for the pilot.
3. **Does search stay fast?** Yes for 2,000 things. With 10,000, one search in twenty takes about 50 milliseconds or more, and the file is large for a phone. Look at it again long before that size.

**Limits of this result:** Claude Code wrote both the searches and the rules in code, so they share the same view of what a reader types. Real names and real readers can show other problems.

**Choices made while building, which the brief does not give:** a search needs at least two letters or digits. More than 100 characters is too long. Results appear after a short pause. At most three suggestions are shown.

| ID | Finding | Affects | Proposal |
|---|---|---|---|
| F18 | When a reader opens a result and goes back, the search box is empty. Keeping the search in the address would repair it, but the browser history would then store it. | Design and privacy | **Decided:** remember the search in that browser tab only, and not in the address. Build and check it before 27-16, and change the sentence about storing on the search page then. |
| F19 | "E" is a small word (M4) and can also be part of a code. "E 80" finds the right road first, but also other things with "80". "E80" finds only the road. | M2 and M4 | **Decided and repaired:** "e" before a number is part of the code. Both searches now find only the road. |
| F20 | Two things with the same name, type and municipality give two equal results. The made-up content has no such case. | H3 | **Decided:** show the parish or the nearest place as well when this happens. Not built yet. |
| F21 | Short forms and Roman numbers do not match: "Sta." for "Santa", or "João 2" for "João II". | M3 | **Decided:** no rule yet. Collect real examples in the pilot first. |

The owner decided on these findings in DEC-038. The matching rules stay in the [search brief](../../docs/planning/27-14-search-brief.md).

## Guide for the screen reader test (D12)

It takes about 10 minutes. The owner uses NVDA (see the change to DEC-036). Use headphones if other people are near.

1. Start NVDA. In its Tools menu, open the Speech Viewer, so the spoken text is on the screen.
2. Open `http://127.0.0.1:4174` in your browser.
3. If you record the test, close other pages first. Keep the recording outside the repository.
4. If NVDA reads Portuguese with a voice for another language, write that down.

The preview must be running during the whole test. In the search box, `NVDA+Space` changes between typing and reading. `E` goes to the next box, and `Shift+E` goes back to it.

Useful keys: `Down arrow` reads the next part. `H` goes to the next heading. `K` goes to the next link. `B` goes to the next button. `Enter` opens. `Esc` closes. `Ctrl` stops the voice.

| Task | What should happen | Yes, no or a note |
|---|---|---|
| 1. Find "Ponte de São Exemplo" in the list and open it | You hear the name as a link, and then the title of the article | |
| 2. Listen to the introduction | It makes sense, although source buttons are between the words | |
| 3. In the key facts, open the source of "Extensão" | You hear "212 m", the source and the earlier wording | |
| 4. Press `Esc` | You are back at the same button | |
| 5. Find out why the year of the first stone is disputed | You hear 1949, 1950 and the reason | |

Try not to look at the screen during the tasks.

Two more tasks belong to the search (H5 of 27-14). Open `http://127.0.0.1:4174/pesquisa/`.

| Task | What should happen | Yes, no or a note |
|---|---|---|
| 6. Type "ponte velha" in the box and wait | You hear "3 resultados". With `Down arrow` you can tell the three bridges apart. | |
| 7. Replace it with "Amsotra" | You hear that nothing was found, and the suggestion "Amostra" | |

### First recording, 1 January 2027

The owner recorded 45 seconds with the screen reader NVDA. Claude Code read the text that NVDA showed as spoken. It did not hear the sound.

- **The list page works.** NVDA read the title, the headings, each name as a link, and the type and place. It also said which things have no article yet.
- **Opening an article gives its page title.** Three articles were opened with the mouse: "Estrada do Exemplo", "Linha do Exemplo" and "Apeadeiro do Fim". Each time NVDA read the page title, the link "Saltar para o conteúdo" and "Protótipo experimental.".
- **Nothing after that was read.** Each article was left after a few seconds. The recording does not show an introduction, an opened source, `Esc` or the disputed year.

No defect was seen in this recording.

### Second recording, 2 January 2027

The owner recorded 93 seconds with NVDA. Claude Code again read the spoken text on the screen, and did not hear the sound.

| Task | Result |
|---|---|
| 1 | Done with another article. The owner opened "Estrada do Exemplo" from the list, and NVDA read its title. |
| 2 | Done with the same article. NVDA read the whole introduction in the right order, with the source buttons and "Provisória". The owner has not yet said if it was clear. |
| 3 | Not done. NVDA read the key facts down to the word "Extensão". No source was opened. |
| 4 and 5 | Not done |
| 6 and 7 | Not done. The search page did not open. |

Two defects were found and repaired on the same day:

- **The address `/pesquisa` gave "not found".** Only `/pesquisa/` worked. The preview now adds the last "/" to the address of every page. This was checked with the search page and an article. A real website needs the same rule, so 27-16 must include it.
- **The source label had no space.** NVDA showed "Fonte1" and "Fontes2, 1". A style rule removed the space between the word and the number. The space is now there, and NVDA reads "Fonte 1" in the third recording.

### Third recording, 2 January 2027

The owner recorded three and a half minutes with NVDA. Claude Code read the spoken text in the same way.

| Task | Result |
|---|---|
| 3 | Done. NVDA read "212 m", opened the source, and read the report, the page, the earlier wording "221 m" and the reason for the correction. |
| 4 | Done. The source closed, and NVDA read the same button again. The recording does not show which key was pressed. |
| 5 | Done. NVDA read that the year is disputed because one source says 1949 and the other says 1950. The source button for more detail was not opened. |
| 6 | Done. NVDA said "5 resultados" and then "3 resultados" during typing. It then read the three bridges, with municipality, state and old name. |
| 7 | **Not done.** The guide was wrong: `E` looks only forward, and the box was behind. NVDA said that there is no next box. The guide is corrected. |

No new defect was seen. The message for task 7 uses the same part of the page as "3 resultados", which NVDA did say. This makes a problem unlikely, but it is not a test. 27-16 tests it.

The owner accepted the result and reported nothing confusing. One person with one screen reader is a small test.

## Limits

- Made-up articles say nothing about real content, speed with many articles, security or public use.
- It was checked in one browser only. An old browser may show all source panels at the end of the page.
- There is no English version, picture or map.
- A missing address shows an empty page with the status "not found".
- The checks are code for this test. They are not the CMR checking tool.

## Clean-up and rollback

`node_modules/`, `.build/` and `dist/` can be made again and are not stored in Git. To remove the prototype, delete this folder. Nothing else depends on it.

## Licence

The code is under [Apache-2.0](../../LICENSE). See [LICENSING.md](../../LICENSING.md).
