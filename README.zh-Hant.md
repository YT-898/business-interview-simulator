# Business Interview Simulator 商業面試模擬器

*顧問、市場營銷、產品、投行、審計、銷售、營運、HR 等職位的 AI 模擬面試*

[![skills.sh](https://skills.sh/b/YT-898/business-interview-simulator)](https://skills.sh/YT-898/business-interview-simulator) [![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE) [![Agent Skill](https://img.shields.io/badge/Agent%20Skill-SKILL.md-6f42c1)](https://agentskills.io)

![Business Interview Simulator](docs/banner.png)

[English](README.md) · **繁體中文** · [简体中文](README.zh-Hans.md)

給商業類實習和畢業生職位用的 AI 模擬面試官，涵蓋顧問、市場營銷、產品經理、商業和數據分析、投行、審計、銷售、營運、HR、管理培訓生、財務、交易和研究。選好職位、公司和階段，它會照頂尖國際公司的真實面試方式跟你面一場，最後給你一份有分數、每點都附證據的 debrief。

它是一個 [Agent Skill](https://agentskills.io)（一個含 `SKILL.md` 的資料夾），Claude 和其他支援這個格式的 AI 工具都能用。

## 功能

- **16 個職位，每個 10 家公司**，分成四組：
  - *Consulting & strategy*：Management Consulting、Business / Data Analyst
  - *Marketing, sales & product*：Marketing / Brand Management、Product Management、Sales & Business Development
  - *Finance & accounting*：Investment Banking、Private Banking / Wealth Management、Sales & Trading、Equity Research、Financial Analyst、Audit & Accounting、Quantitative Trading、Quant / Data Research
  - *Operations & people*：Operations & Supply Chain、Human Resources、Management Trainee / Graduate Programme
  - 另外可以選「其他」，打任何職位名稱，它會現場查那個職位的流程
- **可以指定公司**，或選「Top-firm blend」混合最常見的流程；名單外的公司會現場查
- **5 個階段**：online test、HireVue、first round、superday / final round / assessment centre，或 full process 從頭跑到尾（中途沒過就停，跟真的被刷一樣）
- **真實格式**：限時 OA、對著鏡頭講且沒有任何反應的 HireVue、不同面試官輪流上場的 superday、interviewer-led 和 candidate-led case、product design 和 metrics case、FMCG brand case、sales 的 discovery call role-play、assessment centre（4 個模擬對手的群面、presentation、written case、e-tray、partner interview）、Amazon Leadership Principles 和 P&G PEAK 風格的 behavioural 面試、market making 遊戲、用練習資料庫考 SQL / pandas
- **作答方式跟真的一樣**：真實是打字的就打字，真實是用講的就用講的，有些公司不給紙筆就不准用紙
- **題目會更新**：每次開始前會搜最近的面試報告，debrief 會標出哪些是真的有人被問過
- **答案先驗證**：有數字答案的題目都先用 code 算過才問
- **Debrief**：每個階段的結論、逐題表、引用你自己講過的話、口語版 model answer，還有一段 error log，下次貼回來就能專攻弱點

## 語言

不用另外翻譯版本。設定、教學和 debrief 會用**你的語言**，面試本身預設用**英文**（想換可以直接說），設定表單的文字也會自動翻成你的語言。

## 安裝

### Claude（claude.ai、桌面版和手機 app）
下載這個 repo，把 `plugins/business-interview-simulator/skills/business-interview-simulator` 資料夾壓成 zip，在 Claude 的設定裡上傳成 skill。之後打 `/business-interview-simulator` 或「幫我模擬面試」就會開始，在 Claude 裡設定是用點選的表單。

### Claude Code
```bash
claude plugin marketplace add YT-898/business-interview-simulator
claude plugin install business-interview-simulator@business-interview-simulator
```

### 其他 agent（OpenAI Codex、GitHub Copilot、Gemini CLI、Cursor 等）
```bash
npx skills add YT-898/business-interview-simulator
```
或直接把 skill 資料夾複製到工具的 skills 目錄，例如 `~/.codex/skills/`、`.github/skills/`、`~/.gemini/skills/`。

### 不支援 skill 的聊天 AI
把 `SKILL.md` 和 `references/` 裡的三個檔案貼進對話（或放進自訂 GPT / Gem 的指令），然後說「開始」。會改用文字選單，沒有 code 工具時，數字題只會用已經驗證過的題庫。

## 搭配這些功能效果最好
- **Code execution**：驗算答案，真的執行你寫的 SQL / pandas
- **Web search**：更新面試報告和市場新聞
- **Voice mode**：練 HireVue、phone screen、fit、client case、presentation 和 sales role-play

以上都是選配，沒有的話 skill 會自動退回替代做法。

## 免責聲明

這是獨立的練習工具，跟文中提到的任何公司都沒有關係，也沒有獲得它們的背書或贊助；公司名稱只用來描述公開報告過的面試形式。流程是根據 2026 年 11 月之前的公開面試報告整理，每年都會變。題目都經過改寫，沒有收錄任何保密或受 NDA 保護的內容。分數是練習用的回饋，不代表任何錄取結果。

## 參與貢獻

公司流程很快就會過時，歡迎發 PR 更新 `references/role-profiles.md`：請附日期和來源連結，用自己的話改寫，不要直接複製。有數字答案的題目，請附一段能證明答案的計算或 script。

## 致謝

評分設計（步驟框架、三階 hint、附證據的分數級距）參考自 [CodeTrial](https://github.com/sysprog21/codetrial)（MIT），沒有複製任何 code。

## 授權

[MIT](LICENSE)
