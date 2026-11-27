# Business Interview Simulator

An AI mock interviewer for business internships and graduate roles, with 16 roles in four groups: consulting and strategy (management consulting, business / data analyst); marketing, sales and product (marketing / brand management, product management, sales and business development); finance and accounting (investment banking, private banking, sales and trading, equity research, financial analyst, audit and accounting, quant trading, quant / data research); operations and people (operations and supply chain, human resources, management trainee programmes).

## How it works

1. **Pick a role.** Optionally type one specific firm to copy that firm's process.
2. **Pick a stage:** online test, HireVue-style video, first round, superday / final round / assessment centre, or the full process end to end.
3. **Pick how you answer:** typed, spoken, or worked on paper, matching how that question type is answered in a real interview.
4. **Interview.** The skill runs the stage the way top international firms run it for that role: technicals, consulting cases, product design and metrics, brand cases, sales role-plays, assessment-centre exercises, accounting basics, SQL, mental maths, probability and behavioural questions.
5. **Debrief.** You get a scored, evidence-based debrief with the answers that cost you marks and what to practise next.

Setup and the debrief are in your own language. The interview itself runs in English unless you ask for another language.

## What it runs and sends

- No network calls, no external services, no data collection. Everything stays in your conversation.
- When a code tool is available, Claude checks maths answers with code. For SQL rounds it loads a small fictional dataset from `references/practice-db.md` into a temporary SQLite database.
- The setup and firm forms (HTML kept in `references/setup-form.md` and `references/firm-form.md`) are shown inside the chat. They only send your choices back to the conversation.
- The plugin contains only Markdown, JSON and images: no scripts or executables.

## License

MIT
