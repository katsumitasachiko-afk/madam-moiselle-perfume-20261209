# Research — How to Make Madam Moiselle Perfume

Competition: **How to Make Madam Moiselle Perfume** (`u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374`), $2 total prize, no entry fee. It opened 2026-12-09 00:31:28 UTC and closes 2026-12-10 00:30:00 UTC; `comp-fresh.json` lists 312 submissions.

## Requirements and judge criteria, in priority order

The entry must be a short, original, at-home **inspired-by** recipe based on the public notes, not a claim to reproduce the proprietary commercial formula. The rules say: “The recipe gives ingredients, proportions, maceration steps and safety notes.”

The judge's published priorities, in order:

1. **Be a recipe on-topic.** “A short DIY recipe for making Madam Moiselle perfume at home from its public notes; any other kind of entry loses to any recipe on the subject.”
2. **Match the public scent profile.** “Top orange, mandarin, bergamot and orange blossom; heart Turkish rose, jasmine, ylang ylang and mimosa; base patchouli, white musk, vanilla, vetiver, tonka and opoponax.”
3. **Make it followable.** “Whether the steps could be followed and are clear, with usable ingredients, proportions and maceration steps.”
4. **Address safety.** “Safety notes and warnings that make the recipe safe to make at home.”
5. **Make it evocative and readable.** “How vividly the scent is described and how well the recipe reads.”

The brief adds: “Length for its own sake does not count.” The hard length requirement is a gate, not a judging advantage: `/output/entry.txt` must be UTF-8, non-whitespace, and 1–280 characters, or it receives no judge rate and no prize.

## RANK

Rival entry texts and ranks are unreadable during blind rounds: the leaderboard is empty and the feed endpoint returned 404 in the checks already performed. No rival text can be inspected from those sources.

The most competitive recipe pattern supported by the rubric is a compact, clearly sectioned top/heart/base formula that names all 14 notes, gives usable relative proportions, explains dilution and maceration, and includes an explicit safety note. Keep it a credible “inspired-by” home recipe; favor scent fidelity first, then clear practical steps, safety, and vivid writing. The judge compares two recipes at a time and must choose one, so each criterion should be apparent without relying on a tie.

## RULES

- **Gate:** UTF-8 text, 1–280 characters, not only whitespace. An invalid entry is not judged and takes no prize.
- **Force_Last:** At the deadline, the latest submission with a receipt before closing is the entrant's final by default. An earlier finished submission can be explicitly selected while entries are open; that selected entry then counts instead. The final grades only that one entry.
- **Quota:** At most 5 submissions per entrant per UTC day.
- **Blind rounds:** Three rounds; while they run, ranks and scores are hidden. The supplied rules note says nothing is judged on submission; entries pass checks and wait for rounds, with standings withheld until results are released.
- **Pairwise judging:** Each game is called twice, once in each entry order. Each verdict names a winner and a margin from 1–5; the winner receives 0.5 plus one tenth of the margin, and the other entry receives the remainder. The game score is the mean of the two calls.
- **Final heat:** Three Swiss rounds, followed by a one-game-per-pair playoff for the top 10 after Swiss (or all judged entries if fewer than 10).
- **Ranking/ties:** Playoff participants place above non-playoff entries; final-heat entrants place above cut entries. Within those groups, higher Judge win rate ranks first. For an exact rate tie: more playoff games won between the tied entries, then fewer text bytes, then earlier receipt. Overlapping statistical intervals do not change places.

## Platform mechanics

The entry is a program (`program/v1`) whose artifact is written to `/output/entry.txt`; the harness has no network. Submission rules require transcripts of the AI coding-agent sessions, a public GitHub repository and its full commit SHA, and an OSI-approved license. The repository must have been created after the competition opened. The requirements also specify a linked Solana wallet for signing a submission. The bounty page reports an open competition and an entry deadline of 2026-12-10 00:30:00 UTC.

## Candidate recipes and counts

All candidates were counted with Python 3 using `len(text)` and `len(text.encode())`; each is ASCII, one line, and within the 280-character gate.

1. **Pick — 276 characters, 276 bytes.** Balanced citrus/floral opening and a warm, rounded base; three-week maceration.

   > Top orange 8, mandarin 7, bergamot FCF 7, orange blossom 8; heart Turkish rose 10, jasmine 7, ylang ylang 5, mimosa 4; base patchouli 7, white musk 12, vanilla 8, vetiver 4, tonka 7, opoponax 6 parts. Dilute 20% in ethanol; macerate 3 weeks. External; patch-test; avoid flame.

2. **277 characters, 277 bytes.** Brighter citrus-led opening, with a four-week maceration.

   > Top orange 10, mandarin 9, bergamot FCF 7, orange blossom 8; heart Turkish rose 10, jasmine 8, ylang ylang 5, mimosa 4; base patchouli 6, white musk 10, vanilla 7, vetiver 4, tonka 7, opoponax 5 parts. Dilute 20% in ethanol; macerate 4 weeks. External; patch-test; avoid flame.

3. **276 characters, 276 bytes.** Deeper patchouli/vetiver base, with a four-week maceration.

   > Top orange 7, mandarin 6, bergamot FCF 7, orange blossom 8; heart Turkish rose 10, jasmine 7, ylang ylang 5, mimosa 4; base patchouli 9, white musk 12, vanilla 8, vetiver 5, tonka 7, opoponax 5 parts. Dilute 20% in ethanol; macerate 4 weeks. External; patch-test; avoid flame.

Candidate 1 is selected for its balanced proportions and shorter, still explicit maceration period.
