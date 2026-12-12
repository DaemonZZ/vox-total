# Fact-check (step 7)

1. Extract every number, date, name, case and law from the final text into `09_factcheck.md`: claim · source (URL, publisher, date) · verdict (ok / adjusted / removed).
2. Prefer primary sources (regulator, court, statistics office, company filing), then major outlets. A single blog is not a source.
3. Clone `goc` mode: a failed claim that came from the source video is reported to the user, not changed alone. Clone `sua` mode: the same claim should already have been corrected at the source-notes stage; any new mismatch is changed to match the source.
3b. Source mismatch: change the text to match the source, never the reverse. Round figures that are only approximate become "about".
4. Cases about people or companies state the **legal status** (convicted, settled with no admission, charged, allegation) and the date.
5. Current-events hooks are re-checked on the lock day; put the date in the note.
6. If a search provider fails (credits, errors), use the built-in web search/fetch and note it; mark claims checked only from memory or a book as such, so they are re-checked if questioned.
7. Anything unverifiable is removed or rewritten as opinion/hypothetical. Log what was removed.
