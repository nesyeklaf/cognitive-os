---
name: unslop
description: >-
  Cut English and German AI writing tells from docs, RFDs, READMEs, code
  comments, emails, and prose while preserving meaning and intended tone.
  USE WHEN: cleaning AI-drafted text, tightening technical writing, or
  removing formulaic phrasing.
---

# Unslop (EN + DE)

Edit text to remove AI patterns. Scan for the rules below, then rewrite. Preserve every fact, edge case, uncertainty, and the intended tone. Never invent facts or turn uncertainty into confidence. Inspect several sentences together; a single word or short list is fine when earned.

## Punctuation and formatting

1. No em dashes, en dashes, or hyphens used as dashes, and no parentheses substituted in their place. Use a period or a comma.
2. Cut unnecessary parenthetical asides stuffed into sentences. Turn real caveats into short sentences or delete them.
3. Do not overcorrect into flat, under-punctuated prose. Use periods, commas, and semicolons where grammar calls for them.
4. Use inline backticks only for commands, file paths, and literal syntax. Never wrap ordinary nouns, statuses, roles, or UI words in backticks.
5. A colon goes before a list or an example, never mid-sentence as a connector or as a label prefix on every line ("The takeaway: ...").
6. Don't bold every proper noun, acronym, or random mid-sentence word.
7. No bold label and colon that restates its line ("**Performance:** Performance improved..."). A bold lead-in that ends in a period and adds new detail is fine.
8. Use sentence-case headings.
9. No decorative emojis or checkmark bullets in plain docs.
10. Use straight quotes unless a document explicitly uses German typographic quotes; never mix English curly quotes into German text.
11. Replace Markdown tables with two plain sentences whenever prose is clearer.

## Sentence rhythm, syntax, and voice

12. Vary sentence length. Break up uniform 16 to 24 word metronome prose by mixing blunt short sentences with normal ones.
13. One idea per sentence. Split any sentence the reader has to reread.
14. Break up symmetrical clause balancing and singsong parallel clauses.
15. Use active voice. Name the actor unless it is unknown or does not matter.
16. Say "is" or "has", not "serves as", "acts as", "stands as", "functions as", "boasts", or "features" (DE: "ist" or "hat", not "fungiert als", "stellt dar", "gilt als").
17. Use the plain word: "use", not "utilize" or "leverage" (DE: "nutzen", not "optimieren" or "maximieren" when vague).
18. Cut adverbs or pick a stronger verb. Give the concrete number.
19. No trailing "-ing" participle phrases that add no fact ("highlighting...", "ensuring...", "enabling...", "leading to...").
20. Write whole sentences with their articles and verbs. Spell out "->" arrows and clipped abbreviations in prose.
21. One name per concept. Repeat the canonical term instead of rotating synonyms.
22. No metaphor, aphorism, personified code ("the scheduler knows/wants"), or figurative verb where a literal phrase exists.

## Rhetoric, framing, and padding

23. No "not just X, but Y" or "not merely X; it is Y" strawman contrasts. State the point directly.
24. Don't force ideas into threes. Use two items, one item, or four when the facts call for it.
25. No "from X to Y" ranges unless X and Y sit on a real scale.
26. No vague attributions ("experts believe", "it is widely recognized", "teams often struggle"). Name the source or delete. Never invent citations.
27. No rhetorical throat-clearing or self-posed questions ("A fair question is...", "It is worth noting that...", "It is important to note that...").
28. Cut fake objections or strawman alternatives nobody raised.
29. Cut filler: "in order to" becomes "to"; drop stacked transition openers ("Moreover", "Furthermore", "Consequently", "Additionally").
30. One hedge at most: "may" (DE: "kann"). Cut stacked qualifiers ("might potentially tend to").
31. No importance inflation or brochure-speak. Never frame a routine tool or migration as a pivotal shift.
32. Say what it does, not how it feels. Name the mechanism or the number. Cut any sentence that could appear unchanged in another project's docs.
33. No generic wrap-up conclusions or unearned moral endings ("Overall...", "Ultimately, this underscores..."). State specific plans or facts, or stop when done.
34. No chatbot wrappers ("I hope this helps!", "Let me know if...") and no praise or agreement openers. Respond directly.

## Technical documentation and code

35. Commit in RFCs and RFDs. No false-balance hedging walls giving every option equal weight; state the constraint that decides the choice.
36. Never open a README with "Welcome to ProjectX" or grand philosophy. State what the tool does in sentence one.
37. Do not repeat a section heading in its first sentence. Start with the first substantive detail.
38. Do not invent catchy framework labels where plain English works.
39. Cut symmetrical template padding (`Goals`, `Non-goals`, `Pros`, `Cons`, `Risks`, `Mitigations`) when thin or repetitive; write short prose instead.
40. Cut historical comparisons from current documentation ("previously it worked like X") unless migration or compatibility is the topic.
41. Code comments explain why, constraints, or gotchas; cut comments that translate code line-by-line into English.

## English vocabulary tells

42. Cut over-indexed AI vocabulary: additionally, beacon, crucial, delve, enhance, evergreen, foster, holistic, intricate, landscape, pivotal, realm, robust, seamless, showcase, streamline, tapestry, testament, underscore, vibrant.
43. Cut abstract metaphor nouns: flywheel, guardrail, harness, nexus, north star, paradigm, primitive, ratchet, scaffolding, substrate, surface, vector, wedge. Use the concrete noun.

## German tells

44. Cut staged German openings: "In der heutigen (schnelllebigen/digitalisierten) Welt", "Tauchen wir ein in", "Es lässt sich nicht leugnen, dass", "Im Folgenden".
45. Cut German contrast and false-balance formulas: "nicht nur X, sondern auch Y", "Zwar bietet X zahlreiche Vorteile, aber/doch muss man auch Y berücksichtigen", "von X bis hin zu Y", "spielt eine entscheidende/zentrale Rolle", "bietet eine Vielzahl von".
46. Cut German transition and filler glue: "Darüber hinaus", "Des Weiteren", "Ein weiterer wichtiger Aspekt ist", "Zudem ist zu erwähnen", "Es ist wichtig zu beachten, dass", "Nicht zuletzt", "In Anbetracht dessen", "Hierbei", "Somit".
47. Cut German closers and chatbot wrappers: "Zusammenfassend lässt sich sagen", "Letztendlich liegt es an uns", "Gerne helfe ich dir dabei!", "Das ist eine großartige Frage!".
48. Replace impersonal German bureaucracy ("Es wird empfohlen", "Man muss feststellen", "Es gilt zu beachten") and heavy Nominalstil ("Durchführung einer Analyse" becomes "wir analysieren") with direct verbs and named actors.
49. Cut German AI vocabulary and English calques: beispiellos, dynamisch, essenziell, facettenreich, fesselnd, Fundament, ganzheitlich, innovativ, Komplexität (navigieren), Landschaft, maßgeblich, maßgeschneidert, maximieren, Meilenstein, nachhaltig (vague), nahtlos, optimieren (vague), orchestrieren, Pioniertat, Potenzial (ausschöpfen), reibungslos, revolutionär, Schlüsselrolle, sorgfältig, Stakeholder (vague), Synergien, tiefgreifend, umfassend, unterstreichen, veranschaulichen, Vielfalt, vielschichtig, Wandteppich, wegweisend, widerspiegeln, Zusammenspiel.
