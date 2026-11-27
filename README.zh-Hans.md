# Business Interview Simulator 商业面试模拟器

*咨询、市场营销、产品、投行、审计、销售、运营、HR 等岗位的 AI 模拟面试*

[![skills.sh](https://skills.sh/b/YT-898/business-interview-simulator)](https://skills.sh/YT-898/business-interview-simulator) [![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE) [![Agent Skill](https://img.shields.io/badge/Agent%20Skill-SKILL.md-6f42c1)](https://agentskills.io)

![Business Interview Simulator](docs/banner.png)

[English](README.md) · [繁體中文](README.zh-Hant.md) · **简体中文**

给商业类实习和毕业生职位用的 AI 模拟面试官，涵盖咨询、市场营销、产品经理、商业和数据分析、投行、审计、销售、运营、HR、管培生、财务、交易和研究。选好职位、公司和阶段，它会照顶尖国际公司的真实面试方式跟你面一场，最后给你一份有分数、每点都附证据的 debrief。

它是一个 [Agent Skill](https://agentskills.io)（一个含 `SKILL.md` 的文件夹），Claude 和其他支持这个格式的 AI 工具都能用。

## 功能

- **16 个职位，每个 10 家公司**，分成四组：
  - *Consulting & strategy*：Management Consulting、Business / Data Analyst
  - *Marketing, sales & product*：Marketing / Brand Management、Product Management、Sales & Business Development
  - *Finance & accounting*：Investment Banking、Private Banking / Wealth Management、Sales & Trading、Equity Research、Financial Analyst、Audit & Accounting、Quantitative Trading、Quant / Data Research
  - *Operations & people*：Operations & Supply Chain、Human Resources、Management Trainee / Graduate Programme
  - 另外可以选「其他」，输入任何职位名称，它会现场查那个职位的流程
- **可以指定公司**，或选「Top-firm blend」混合最常见的流程；名单外的公司会现场查
- **5 个阶段**：online test、HireVue、first round、superday / final round / assessment centre，或 full process 从头跑到尾（中途没过就停，跟真的被刷一样）
- **真实格式**：限时 OA、对着镜头讲且没有任何反应的 HireVue、不同面试官轮流上场的 superday、interviewer-led 和 candidate-led case、product design 和 metrics case、FMCG brand case、sales 的 discovery call role-play、assessment centre（4 个模拟对手的群面、presentation、written case、e-tray、partner interview）、Amazon Leadership Principles 和 P&G PEAK 风格的 behavioural 面试、market making 游戏、用练习数据库考 SQL / pandas
- **作答方式跟真的一样**：真实是打字的就打字，真实是用讲的就用讲的，有些公司不给纸笔就不准用纸
- **题目会更新**：每次开始前会搜最近的面试报告，debrief 会标出哪些是真的有人被问过
- **答案先验证**：有数字答案的题目都先用 code 算过才问
- **Debrief**：每个阶段的结论、逐题表、引用你自己讲过的话、口语版 model answer，还有一段 error log，下次贴回来就能专攻弱点

## 语言

不用另外翻译版本。设置、教学和 debrief 会用**你的语言**，面试本身默认用**英文**（想换可以直接说），设置表单的文本也会自动翻成你的语言。

## 安装

### Claude（claude.ai、桌面版和手机 app）
下载这个 repo，把 `plugins/business-interview-simulator/skills/business-interview-simulator` 文件夹压成 zip，在 Claude 的设置里上传成 skill。之后打 `/business-interview-simulator` 或「帮我模拟面试」就会开始，在 Claude 里设置是用点击的表单。

### Claude Code
```bash
claude plugin marketplace add YT-898/business-interview-simulator
claude plugin install business-interview-simulator@business-interview-simulator
```

### 其他 agent（OpenAI Codex、GitHub Copilot、Gemini CLI、Cursor 等）
```bash
npx skills add YT-898/business-interview-simulator
```
或直接把 skill 文件夹拷贝到工具的 skills 目录，例如 `~/.codex/skills/`、`.github/skills/`、`~/.gemini/skills/`。

### 不支持 skill 的聊天 AI
把 `SKILL.md` 和 `references/` 里的所有文件贴进对话（或放进自定义 GPT / Gem 的指令），然后说「开始」。会改用文本菜单，没有 code 工具时，数字题只会用已经验证过的题库。

## 搭配这些功能效果最好
- **Code execution**：验算答案，真的运行你写的 SQL / pandas
- **Web search**：更新面试报告和市场新闻
- **Voice mode**：练 HireVue、phone screen、fit、client case、presentation 和 sales role-play

以上都是选配，没有的话 skill 会自动退回替代做法。

## 免责声明

这是独立的练习工具，跟文中提到的任何公司都没有关系，也没有获得它们的背书或赞助；公司名称只用来描述公开报告过的面试形式。流程是根据 2026 年 11 月之前的公开面试报告整理，每年都会变。题目都经过改写，没有收录任何保密或受 NDA 保护的内容。分数是练习用的回馈，不代表任何录取结果。

## 参与贡献

公司流程很快就会过时，欢迎发 PR 更新 `references/role-profiles.md`：请附日期和来源链接，用自己的话改写，不要直接拷贝。有数字答案的题目，请附一段能证明答案的计算或脚本。

## 致谢

评分设计（步骤框架、三阶 hint、附证据的分数级距）参考自 [CodeTrial](https://github.com/sysprog21/codetrial)（MIT），没有拷贝任何 code。

## 授权

[MIT](LICENSE)
