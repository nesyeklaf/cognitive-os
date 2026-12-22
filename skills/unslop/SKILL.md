---
disable-model-invocation: false
name: unslop
description: >-
  Edit English or German prose for clarity and natural voice. Use unpack when the reader first needs a technical explanation.
---

# Edit for meaning and voice

Read the passage as a whole. Identify who needs to know what, which facts are certain and which words carry contractual or technical meaning. Preserve scope, conditions, uncertainty, numbers, references, quotations, code and the writer's voice. When the evidence is weak, keep the uncertainty visible.

Lead with the answer, decision or action. Name the actor when known. Show what happened and why it matters. Replace slogans with mechanisms and vague claims with existing evidence. Never invent precision. Cut empty introductions, repeated summaries, rhetorical questions, filler, unnecessary contrasts and stories about the writing process.

Use familiar words, consistent terminology and varied sentence lengths. Break up sentences the reader must reread. Keep comparisons that distinguish real alternatives. Drop mechanical lists, decorative headings, bold labels and tables that add little. Preserve required structure. Use natural punctuation and typography for the language and publication.

- English: replace inflated verbs and generic praise with specific actions. Keep a technical term when a simpler substitute changes the meaning.
- Deutsch: Streiche leere Einstiege wie „In der heutigen Zeit“. Ersetze „Es wird empfohlen“ durch die zuständige Person und ihre Handlung, sofern sie bekannt ist. Behalte präzise Fachbegriffe und echte Gegensätze bei.
- In documentation, link changing details to their source. Comments should explain constraints and surprising decisions. In a decision record, state the chosen option and the decisive trade-off.

Return the edited text in the requested format. Compare it with the original for lost facts, edge cases and shifts in certainty before delivery.

## Write for the reader

Apply these rules while drafting. Then review each finished text, title and body together, even in a batch. Check conditions, limits and failure cases against the source. Return the result without editing notes unless requested.

- Describe what someone does and the observable result. Write "The importer accepts both rows" rather than listing response fields. Distinguish rejecting two rows from aborting the import.
- Keep exact names, values, units and status codes when they define the contract. Leave other identifiers in the specification unless readers need them. State required outcomes separately from implementation choices. Preserve binding constraints.
- Write names, labels, versions and status codes such as HTTP 403 in plain text. Use quotation marks for exact wording, such as "Access denied", not for emphasis. Reserve code formatting for syntax readers need to copy.
- Start directly below the title without a redundant heading. Use plain bullets unless readers need a checklist. Keep short values on the same line as their labels. Omit empty sections and placeholders. Respect required formats.
- State each fact once. Link to the authoritative source instead of repeating details. Keep enough context to understand the text on its own.

## Writing rules

Read several sentences together before applying the rules below. Then rewrite the passage. Keep every fact and edge case. Preserve the intended tone and degree of uncertainty. Never add unsupported claims or present uncertainty as fact. A single word or a short list is fine when it suffices.

## Punctuation and formatting

1. Use a period or comma instead of a dash. Do not use em dashes, en dashes or hyphens as dashes. Do not substitute parentheses.
2. Cut unnecessary parenthetical asides stuffed into sentences. Turn real caveats into short sentences or delete them.
3. Do not overcorrect into flat, under-punctuated prose. Use periods, commas, and semicolons where grammar calls for them.
4. Use inline backticks only for commands, file paths, and literal syntax. Never wrap ordinary nouns, statuses, roles, or UI words in backticks.
5. Use a colon to introduce a list or an example. Do not use one to join clauses or start every line with a label such as "The takeaway: ...".
6. Use bold sparingly. Leave ordinary mentions of names, acronyms and individual words unbolded.
7. No bold label and colon that restates its line ("**Performance:** Performance improved..."). A bold lead-in that ends in a period and adds new detail is fine.
8. Use sentence-case headings.
9. Leave decorative emojis and checkmark bullets out of plain documentation.
10. Use straight quotes unless the document uses German typographic quotes. Never mix English curly quotes into German text.
11. Replace Markdown tables with two plain sentences whenever prose is clearer.

## Sentence rhythm, syntax, and voice

12. Vary sentence length. Break up uniform 16 to 24 word metronome prose by mixing blunt short sentences with normal ones.
13. Keep each sentence to one idea. Split any sentence the reader has to reread.
14. Break up strings of clauses that repeat the same rhythm or contrast.
15. Use active voice. Name the actor unless it is unknown or does not matter.
16. Say "is" or "has", not "serves as", "acts as", "stands as", "functions as", "boasts", or "features" (DE: "ist" or "hat", not "fungiert als", "stellt dar", "gilt als").
17. Choose the plain word. Write "use" instead of "utilize" or "leverage". In German, prefer "nutzen" to vague uses of "optimieren" or "maximieren".
18. Cut adverbs or choose a more precise verb. Give the actual number.
19. No trailing "-ing" participle phrases that add no fact ("highlighting...", "ensuring...", "enabling...", "leading to...").
20. Write whole sentences with their articles and verbs. Spell out "->" arrows and clipped abbreviations in prose.
21. Use one name for each concept. Repeat it instead of cycling through synonyms.
22. Use literal verbs. Avoid metaphors, aphorisms and claims that code thinks or wants something, such as "the scheduler knows" or "the scheduler wants".

## Rhetoric, framing, and padding

23. State the point directly. Cut invented contrasts such as "not just X, but Y" and "not merely X; it is Y".
24. Let the facts determine the length of a list. Do not force ideas into groups of three.
25. Use "from X to Y" only for a range on a real scale.
26. Avoid vague claims such as "experts believe", "it is widely recognized" or "teams often struggle". Name the source or remove the claim. Never invent citations.
27. Remove rhetorical introductions and questions the writer immediately answers. Cut phrases such as "A fair question is...", "It is worth noting that..." and "It is important to note that...".
28. Cut objections nobody raised and arguments against positions nobody took.
29. Replace "in order to" with "to". Cut unnecessary transitions such as "Moreover", "Furthermore", "Consequently" and "Additionally".
30. Use at most one qualifier to mark uncertainty. Replace "might potentially tend to" with "may", or use "kann" in German.
31. No importance inflation or brochure-speak. Never frame a routine tool or migration as a pivotal shift.
32. Say what it does, not how it feels. Name the mechanism or the number. Cut any sentence that could appear unchanged in another project's docs.
33. No generic wrap-up conclusions or unearned moral endings ("Overall...", "Ultimately, this underscores..."). State specific plans or facts, or stop when done.
34. Answer directly. Skip opening praise or agreement and stock phrases such as "I hope this helps!" or "Let me know if...".

## Technical documentation and code

35. In RFCs and RFDs, commit to a choice. Name the constraint that decides it instead of giving every option equal weight.
36. Say what the tool does in the first sentence of a README. Skip "Welcome to ProjectX" and broad statements of philosophy.
37. Do not repeat a section heading in its first sentence. Start with the first substantive detail.
38. Use plain language instead of inventing catchy names for methods.
39. Remove empty or repetitive sections. If headings such as "Goals", "Non-goals", "Pros", "Cons", "Risks" and "Mitigations" add little, write a short paragraph instead.
40. Keep comparisons with older versions out of current documentation unless the topic is migration or compatibility.
41. Explain reasons, constraints and surprising behavior in code comments. Remove comments that restate the code line by line.

## English word choice

42. Avoid words that appear too often in AI drafts: additionally, beacon, crucial, delve, enhance, evergreen, foster, holistic, intricate, landscape, pivotal, realm, robust, seamless, showcase, streamline, tapestry, testament, underscore, vibrant.
43. Use a concrete noun instead of an abstract metaphor. Watch for these terms: flywheel, guardrail, harness, nexus, north star, paradigm, primitive, ratchet, scaffolding, substrate, surface, vector, wedge.

## German word choice

44. Remove stock German openings: "In der heutigen (schnelllebigen/digitalisierten) Welt", "Tauchen wir ein in", "Es lässt sich nicht leugnen, dass", "Im Folgenden".
45. Cut German contrast and false-balance formulas: "nicht nur X, sondern auch Y", "Zwar bietet X zahlreiche Vorteile, aber/doch muss man auch Y berücksichtigen", "von X bis hin zu Y", "spielt eine entscheidende/zentrale Rolle", "bietet eine Vielzahl von".
46. Cut German filler and unnecessary transitions: "Darüber hinaus", "Des Weiteren", "Ein weiterer wichtiger Aspekt ist", "Zudem ist zu erwähnen", "Es ist wichtig zu beachten, dass", "Nicht zuletzt", "In Anbetracht dessen", "Hierbei", "Somit".
47. Cut German closers and chatbot wrappers: "Zusammenfassend lässt sich sagen", "Letztendlich liegt es an uns", "Gerne helfe ich dir dabei!", "Das ist eine großartige Frage!".
48. Name the actor and use a direct verb. Avoid impersonal wording such as "Es wird empfohlen", "Man muss feststellen" and "Es gilt zu beachten". Replace noun phrases such as "Durchführung einer Analyse" with "wir analysieren".
49. Cut German AI vocabulary and English calques: beispiellos, dynamisch, essenziell, facettenreich, fesselnd, Fundament, ganzheitlich, innovativ, Komplexität (navigieren), Landschaft, maßgeblich, maßgeschneidert, maximieren, Meilenstein, nachhaltig (vague), nahtlos, optimieren (vague), orchestrieren, Pioniertat, Potenzial (ausschöpfen), reibungslos, revolutionär, Schlüsselrolle, sorgfältig, Stakeholder (vague), Synergien, tiefgreifend, umfassend, unterstreichen, veranschaulichen, Vielfalt, vielschichtig, Wandteppich, wegweisend, widerspiegeln, Zusammenspiel.

## Technical prose and final checks

50. Format a command, path or literal as code when readers need its exact syntax. Write "Check the status with `git status`", not "Check the `status`".
51. Leave names, roles, labels, versions and status codes unstyled. Write "Mailgate returns HTTP 403" without backticks or bold.
52. Quote exact wording, not ordinary terms. Write "Select Save" for an action and 'The message reads "Access denied"' for a verbatim message.
53. Include an identifier if readers must match it to a contract, input or diagnostic. Otherwise describe its meaning and link to the specification.
54. State the observable effect. If one row fails, say whether the importer saves the other rows. A list of response fields does not answer that question.
55. Start the text below its title. Skip an opening heading such as "Description" unless the format requires it.
56. Use bullets for items, numbers for an ordered procedure and checkboxes only when someone will mark items complete.
57. Keep a short value beside its label, as in "Status: Approved". Do not turn the label into a heading.
58. Omit empty sections and placeholders. If a missing fact affects a decision, say what remains unknown rather than inventing a value.
59. State a fact once. Where another document owns the detail, link to it and give only the context readers need here.
60. Separate the required result from the proposed implementation. "Retries must not create duplicate orders" does not require a particular database unless the contract says so.
61. Apply the rules while drafting. Then check each finished title and body together against the source, including every item in a batch. Verify names, numbers, units, limits, exceptions, failure cases and uncertainty.
