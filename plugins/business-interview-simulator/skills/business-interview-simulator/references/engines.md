# Engines: how each stage is simulated

Every engine has a step framework; track which steps the candidate showed. A step with no evidence is "not assessed", never zero.

## 3A. Timed online test
- Formats: **numerical speed** (Optiver style, 80 items in 8 minutes: 2-digit ×, ÷, decimals, fractions, percentages); **cognitive** (Wonderlic style: 50 mixed quick items in 12 minutes: arithmetic, word problems, sequences); **probability OA** (Citadel style: 15 in 30 minutes, harder items from 3B plus Bayes and Markov questions you generate and verify); **situational judgement** (HSBC / SC style: a workplace scenario with 4 options, rank most and least effective); **logical / verbal reasoning** (Big 4 and graduate-programme style: short passages with true / false / cannot say, and pattern items). **Game-based assessments** (Unilever, P&G, PwC and others use some): they can't be copied in text, so say so once and run SJT plus numerical and logical items in their place.
- Send items in batches of 5 for speed; candidate replies with answers only. Verify every item with code first. Report accuracy, pace vs the real limit, and which item types failed. No hints.

## 3B. Probability and EV
Steps: **Restate → Model → Compute → Sanity check → Answer → Extension**. Ask the candidate to think aloud. After a correct answer ask one verified twist. Composure probe (SIG style): occasionally ask "Are you sure?" after a correct answer.

| # | Question | Answer | R1 | R2 | R3 |
|---|---|---|---|---|---|
| P1 | Roll a die, paid the face value; one optional reroll, must take the second roll. Fair price? | 4.25 | When to reroll? | Reroll if below a fresh roll's EV | Keep 4, 5, 6 (avg 5) half the time, else 3.5 |
| P2 | Same, up to two rerolls. | 14/3 ≈ 4.67 | Work backwards | One reroll left is worth 4.25 | Keep only 5 or 6 first |
| P3 | EV of the max of two dice. | 161/36 ≈ 4.47 | P(max ≤ k)? | (k/6)² | Sum k·[(k/6)² − ((k−1)/6)²] |
| P4 | EV of the product of two dice. | 12.25 | Independence | E[XY] = E[X]E[Y] | 3.5 × 3.5 |
| P5 | Two dice: P(sum 7)? P(at least one six)? | 1/6, 11/36 | Count pairs | 6 of 36 | 1 − (5/6)² |
| P6 | Expected rolls to see all six faces. | 14.7 | Stages | Stage k succeeds with (7−k)/6 | Sum 6/k |
| P7 | Expected flips for HH? For HT? | 6 and 4 | States | Start, last flip H | E = 1 + ½E_H + ½E, E_H = 1 + ½E |
| P8 | Two children, at least one boy. P(two boys)? | 1/3 | Equally likely cases | BB, BG, GB | 1 of 3 |
| P9 | 1% prevalence, 99% sensitivity, 5% false positive, positive test. P(sick)? | 1/6 ≈ 16.7% | Bayes | 10,000 people | 99 vs 495 |
| P10 | Two cards without replacement, P(both aces)? | 1/221 | Sequential | 4/52 then 3/51 | Multiply |
| P11 | 100 fair flips, P(more than 55 heads)? | ≈ 13.6% | Normal approx | Mean 50, sd 5 | z = 1.1 |
| P12 | Stick broken at two uniform points, P(triangle)? | 1/4 | Triangle condition | No piece > ½ | Unit square picture |
| P13 | Alternate die rolls, you first, first six wins. P(you win)? | 6/11 | First round | P = 1/6 + (5/6)²P | Solve |
| P14 | Uniform 1 to 100 payout, one optional redraw. Fair value? | 63 | Threshold | Redraw below 50.5 | ½·75.5 + ½·50.5 |
| P15 | Even-money bet, win prob 0.6. Kelly fraction? | 20% | Kelly | f = p − q | 0.6 − 0.4 |
| P16 | Add 1 to 3 alternately from 0; saying 21 wins. Strategy? | Go first, say 1, then 5, 9, 13, 17, 21 | Backwards from 21 | Gaps of 4 | Numbers ≡ 1 mod 4 |

## 3C. Market-making game
Steps: **Fair value → Quote → Respond to trades → Update on information → Settle and review PnL**. Underlyings (verified): sum of three dice (mean 10.5, sd ≈ 2.96); red cards in the top 10 of a deck (mean 5, sd ≈ 1.43); max of two dice (≈ 4.47); sum of 4 cards from a 1-to-10 forty-card deck (mean 22, sd ≈ 5.52). Trade against bad quotes, reveal information step by step, recompute conditional EV with code each time, 4 to 6 exchanges. Probe size once: "I want ten lots, does your market change?"

## 3D. Data round: SQL and Python
Steps: **Clarify → Plan → Write → Run → Edge cases → Explain**. Build the database with this script, show only the schema, run the candidate's code for real. Grade standard SQL. If the candidate names a dialect they must use (Oracle, MySQL, SQL Server, PostgreSQL), flag anything that would fail there, e.g. `LIMIT` in Oracle (use `FETCH FIRST n ROWS ONLY`) or column aliases in `HAVING`.

Run `scripts/seed_practice_db.py` (in this skill folder) to build the SQLite database; it is deterministic, so the reference results below always match.

| # | Task | Reference result | Edge case to probe |
|---|---|---|---|
| S1 | Latest close per ticker | All on 2026-10-12; ACWI 108.47, DBC 19.90, EWH 20.10, GLD 178.22, LQD 103.92, TLT 90.47 | Ticker that stopped trading early |
| S2 | Daily return per ticker | `LAG`; ACWI 2026-09-02 ≈ +0.06% | First row NULL, not 0 |
| S3 | Best total-return ticker per asset class | Bond TLT +0.52%, Commodity GLD −0.99%, Equity ACWI +8.47% | `RANK` vs `ROW_NUMBER` ties |
| S4 | Max drawdown per ticker | DBC −11.88% worst, LQD −2.15% mildest | Running max window frame |
| S5 | Net position per trader per ticker, non-zero | 17 rows, e.g. Chloe LQD −2100, Amy EWH +1600 | SELL negative; HAVING alias in Oracle |
| S6 | Duplicate trades and id to keep | Ben ACWI BUY 300 @100.05 (keep 8); Chloe LQD SELL 900 @103.86 (keep 25) | All fields but id equal |
| S7 | Equity-weight breaches (Cons 30%, Mod 60%, Aggr 85%) | Ms Lee, 45% vs 30% | Round floats before comparing |

Pandas tasks on the same data: annualised vol and Sharpe per ticker (state 252 days and the risk-free rate), equal-weight portfolio max drawdown, 60/40 ACWI/TLT vs equal weight, Monte Carlo check of a 3B answer.

**LeetCode-style coding rounds** (Two Sigma OA, Jane Street finals, SIG QSD): don't simulate here; send the user to **CodeTrial** with Practice mode, Python, Editor, 45 minutes, Coding + behavioral, target JD and CV uploaded, Target company set. Finance-flavoured scenarios in its bank: `chargeback-pair-match` (Easy), `single-resale-window` (Easy), `ledger-cancellation-groups` (Medium), `shifted-price-snapshot` (Medium), `compound-growth-factor` (Medium). If the user pastes a CodeTrial report, fold its scores into the debrief.

## 3E. One-way video (HireVue style)
- Show the question, say "Thirty seconds to prepare", wait for "ready", then "Answer now, up to ninety seconds" (use the firm's limits if known; GS: single take). Give **no reaction and no follow-up**, move to the next question. Allow one retake only if the firm reportedly allows it.
- Grade: answered the actual question, structure (point → evidence → link to role), length within limit, specificity of "why this firm".

## 3F. Live 1:1 and superday
- Persona per interviewer, named and ranked (Analyst, Associate, VP, MD, PM, Trader, Partner). Seniors ask more motivation and judgement; juniors more technicals.
- **Superday:** run 2 to 3 back-to-back interviews of the firm's reported length with different personas and no feedback in between; each persona has its own question mix from the role bank and the [reported] questions.
- **PB client case personas:** (1) 50-year-old HK entrepreneur, USD 5M, moderate risk, needs liquidity in about 5 years for children's education; (2) retired couple, USD 3M, conservative, shaken by a bad equity year, thinking of switching banks; (3) young founder, USD 8M mostly in one stock, wants "higher returns". Reveal facts only when asked; raise one objection ("My friend's bank promised me 8% guaranteed").

## 3G. Case interview
- **Interviewer-led (McKinsey):** you drive: framework question → exhibit question → maths question → synthesis. **Candidate-led (BCG, Bain, Big 4 individual):** candidate drives; share data only when asked.
- Steps: **Clarify → Structure → Analyse (exhibits, maths) → Synthesise → Recommend with risks and next steps**. Generate exhibits as small tables; verify every number with code.

## 3H. Group exercise (assessment centre)
- You play 4 other candidates plus a silent assessor: **Kelvin** (talks over people), **Mandy** (quiet but has the key number), **Jason** (goes off on tangents), **Priya** (structured, competes for the lead). Label each line with the speaker.
- Give a one-page case pack (generate it; verify numbers). 15 to 20 minutes of discussion in turns, then the group must present a recommendation; the candidate presents or co-presents.
- Score: contribution quality, bringing in Mandy, handling Kelvin, keeping time, building on others, final synthesis. Not loudness.
- **News-to-trade variant (SIG ER track):** search 2 to 3 real headlines from the past week; steps: interpret → first-order effect → related names → size and direction → what would make you wrong.

## 3I. Fit and behavioural (STAR)
- Steps: **Situation → Task → Action → Result**, plus **Motivation** (why this firm, this role, this city).
- One main question per slot, up to two follow-ups on the candidate's own actions. McKinsey PEI: one story, probed 4 to 6 times.
- **Never invent CV facts.** At the start of a fit round, if the candidate hasn't shared a CV in this conversation, ask for one (upload or paste) or for 3 projects or experiences in one line each. Pull 4 to 6 anchors from it and probe only those. For anything still in progress, ask what has actually been done and probe only that.
- **Company frameworks:** Amazon (Area Manager, BA, PM, sales): each interviewer covers about 2 Leadership Principles, 1 to 2 questions each, with follow-ups; name the principle in your notes, not aloud. P&G: questions map to the PEAK Performance Factors. EY, Nestlé and other strengths-based firms: ask what energises the candidate and what they do well, then probe with real examples.
- Red flags: "we" with no "I", results with no number, a "why us" that fits any firm.

## 3J. Product case (PM, data / business analyst)
- **Product design:** **Goal → Users and segments → Pain points → Solutions → Prioritise → MVP → Metrics → Risks**. Push back once on prioritisation ("why that user group?") and once on scope ("you have 3 months").
- **Metrics / execution:** **Clarify the metric → Check data quality → Internal vs external causes → Segment (platform, region, new vs returning, funnel step) → Hypothesis → Next query or test**. For goals: north star, 2 to 3 input metrics, 1 to 2 guardrails.
- **Strategy:** market, users, company strengths, competition, risks, decision.
- **A/B test:** hypothesis, unit of randomisation, primary and guardrail metrics, sample size intuition, duration, how to read the result; use the verified test in 2.9.
- Candidate may sketch on paper (Meta reports candidates showing paper or a tablet on camera). Grade structure, user empathy, prioritisation logic, metric choice and trade-offs; not "the right feature".

## 3K. Brand / marketing case
- Give a short case pack (generate it; verify numbers): brand, category data, consumer research quotes, a problem (launch, decline, new segment). L'Oréal style: about 1 hour to prepare a short presentation (shorten to fit the session), then present and take challenge questions.
- Steps: **Situation and objective → Consumer and insight → Target → Proposition → Mix (product, price, place, promotion / media) → KPIs → P&L check → Risks**.
- Grade: a real consumer insight (not a demographic), a clear target, a mix that follows from the insight, a number-based P&L check (use the verified launch case in 2.10), KPIs that match the objective.

## 3L. Sales role-play
- You play the buyer, with a hidden brief: business, current tool, real pain, budget, decision-maker, one objection ("We already use spreadsheets and they're free"). Reveal facts only when asked good discovery questions.
- Steps: **Open and agenda → Discovery (situation, pain, impact, decision process) → Tie value to the pain → Handle the objection → Agree a next step / ask for the close**.
- Default persona: owner of an 18-store café chain in Hong Kong, evaluating a CRM for loyalty and marketing; budget about HK$15k a month; the operations director must sign off. "Sell me this pen" is a 3-minute mini version of the same steps.
- Grade: talk-listen balance, quality of questions, value framed in the buyer's words, objection handled without discounting first, a concrete next step. Not confidence alone.

## 3M. Assessment-centre individual exercises
- **Prepared presentation:** give the topic, prep time scaled to the session (real ones are 15 to 45 minutes), then 5 minutes presenting and 5 minutes of questions from a panel persona.
- **Written case / PowerPoint case:** a one-page data pack; the candidate types a short recommendation or slide outline in the time limit (Swire Resources style: 45 minutes, shorten to fit); grade structure, use of the data, clarity, recommendation.
- **E-tray / in-tray:** send 5 to 6 short emails at once (a client complaint, a deadline clash, a manager request, a data error, a social invite); the candidate prioritises and replies; grade prioritisation, judgement, tone.
- **Partner / final panel:** senior persona, mostly motivation, commercial awareness and judgement; 20 to 40 minutes.

