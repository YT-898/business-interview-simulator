# Business Interview Simulator

*AI mock interviews for consulting, marketing, product, banking, audit, sales, operations, HR and more*

[![skills.sh](https://skills.sh/b/YT-898/business-interview-simulator)](https://skills.sh/YT-898/business-interview-simulator) [![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE) [![Agent Skill](https://img.shields.io/badge/Agent%20Skill-SKILL.md-6f42c1)](https://agentskills.io)

![Business Interview Simulator](docs/banner.png)

**English** · [繁體中文](README.zh-Hant.md) · [简体中文](README.zh-Hans.md)

An AI mock interviewer for business internships and graduate roles: consulting, marketing, product management, business and data analysis, banking, audit, sales, operations, HR, management trainee programmes, finance, trading and research. Pick a role, a firm and a stage, and it runs an interview modelled on how top international firms actually interview, then gives you a scored, evidence-based debrief.

It's an [Agent Skill](https://agentskills.io) (a `SKILL.md` folder), so it works in Claude and in other AI tools that support the format.

## What it does

- **16 roles, 10 firms each**, in four groups:
  - *Consulting & strategy*: Management Consulting, Business / Data Analyst
  - *Marketing, sales & product*: Marketing / Brand Management, Product Management, Sales & Business Development
  - *Finance & accounting*: Investment Banking, Private Banking / Wealth Management, Sales & Trading, Equity Research, Financial Analyst, Audit & Accounting, Quantitative Trading, Quant / Data Research
  - *Operations & people*: Operations & Supply Chain, Human Resources, Management Trainee / Graduate Programme
  - plus "other": type any role and it researches the process on the spot
- **Pick a specific firm** or a "top-firm blend"; firms outside the list are researched live
- **5 stages**: online test, HireVue, first round, superday / final round / assessment centre, or the full process (stops early if you'd have been cut)
- **Real formats**: timed OAs, one-way video with no reactions, superdays with different interviewer personas, interviewer-led and candidate-led cases, product design and metrics cases, FMCG brand cases, sales discovery-call role-plays, assessment centres (group exercise with four simulated candidates, presentations, written cases, e-trays, partner interviews), Amazon Leadership Principles and P&G PEAK-style behavioural rounds, market-making games, a SQL / pandas round on a practice database
- **Answer like the real thing**: typed where the real test is typed, spoken where it's spoken, no paper where firms reportedly allow none
- **Fresh questions**: before each session it searches for recently reported questions and marks them in the debrief
- **Verified answers**: numeric answers are computed with code before they're asked
- **Debrief**: verdict per stage, a question-by-question table, quotes from your own answers, spoken-style model answers, and an error log you can paste back next time

## Languages

You don't need a translated copy. The skill replies in **your** language for setup, coaching and the debrief, and runs the interview in **English** by default (switch by asking). The setup form's labels are translated to your language automatically.

## Install

### Claude (claude.ai and the desktop / mobile apps)
Download this repo, zip the folder `plugins/business-interview-simulator/skills/business-interview-simulator`, and upload it as a skill in Claude's settings. Then type `/business-interview-simulator` or "mock interview me". In Claude the setup is a clickable form.

### Claude Code
```bash
claude plugin marketplace add YT-898/business-interview-simulator
claude plugin install business-interview-simulator@business-interview-simulator
```

### Other agents (OpenAI Codex, GitHub Copilot, Gemini CLI, Cursor and more)
```bash
npx skills add YT-898/business-interview-simulator
```
Or copy the skill folder into your tool's skills directory, for example `~/.codex/skills/`, `.github/skills/`, or `~/.gemini/skills/`.

### Any chat AI without skill support
Paste `SKILL.md` and the three files in `references/` into the chat (or into a custom GPT / Gem's instructions) and say "start". You'll get the plain-text menu instead of the clickable form, and without a code tool it sticks to the pre-verified question bank for numeric questions.

## Works best with
- **Code execution**: verifies maths and runs your SQL / pandas for real
- **Web search**: refreshes reported questions and market news
- **Voice mode**: for HireVue, phone screens, fit, client cases, presentations and sales role-plays

Every one of these is optional; the skill falls back gracefully.

## Disclaimer

This is an independent practice tool. It is not affiliated with, endorsed by, or sponsored by any firm named in it; firm names are used only to describe publicly reported interview formats. Processes are rebuilt from public candidate reports as of November 2026 and change every cycle. Questions are paraphrased; no confidential or NDA-protected material is included. Scores are coaching feedback, not a prediction of any hiring decision.

## Contributing

Firm processes go stale fast. Pull requests are welcome for `references/role-profiles.md`: include the date, the source link, and paraphrase rather than copy. Questions with numeric answers need a short script or calculation that proves the answer.

## Credits

Scoring ideas (step frameworks, hint ladder, evidence-based bands) are adapted from [CodeTrial](https://github.com/sysprog21/codetrial) (MIT). No code was copied.

## License

[MIT](LICENSE)
