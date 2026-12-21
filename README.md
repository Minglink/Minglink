<h1 align="center">MingLin / Minglink</h1>

<p align="center">
  <strong>AI 工具、逆向工程、大模型边缘研究与破甲工作流开发者</strong><br />
  把逆向分析接入 AI，把模型边界研究做成可复现的破甲工作流，把实践沉淀成知识。
</p>

<p align="center">
  <a href="https://github.com/Minglink"><img src="https://img.shields.io/badge/GitHub-Minglink-181717?style=flat-square&amp;logo=github" alt="GitHub Minglink" /></a>
  <a href="https://github.com/Minglink?tab=repositories&amp;q=&amp;type=source&amp;language=&amp;sort=stargazers"><img src="https://img.shields.io/github/stars/Minglink?affiliations=OWNER&amp;style=flat-square&amp;label=Total%20Stars&amp;color=bf8700" alt="Total GitHub stars" /></a>
  <a href="https://github.com/Minglink?tab=followers"><img src="https://img.shields.io/github/followers/Minglink?style=flat-square&amp;label=Followers&amp;color=238636" alt="GitHub followers" /></a>
  <a href="https://github.com/Minglink?tab=repositories"><img src="https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fapi.github.com%2Fusers%2FMinglink&amp;query=%24.public_repos&amp;label=Public%20Repos&amp;style=flat-square&amp;color=0969da" alt="Public repositories" /></a>
  <a href="https://openorigin.link/"><img src="https://img.shields.io/badge/O%E7%AB%99%20OpenOrigin-%E7%A0%B4%E7%94%B2%E6%8A%80%E6%9C%AF%E4%BA%A4%E6%B5%81%E8%AE%BA%E5%9D%9B-f43f5e?style=flat-square" alt="OpenOrigin Forum" /></a>
  <a href="https://github.com/Minglink/Minglink/commits"><img src="https://img.shields.io/github/last-commit/Minglink/Minglink?style=flat-square&amp;label=Profile%20Updated&amp;color=8250df" alt="Profile last updated" /></a>
</p>

<p align="center">
  <strong>简体中文</strong> · <a href="./README.en.md">English</a> · <a href="./README.ja.md">日本語</a><br />
  <a href="#focus--boundary-research">研究与方向</a> ·
  <a href="#selected-projects">精选项目</a> ·
  <a href="#toolbox">技术与工具</a> ·
  <a href="https://openorigin.link/">O站社区</a> ·
  <a href="https://github.com/Minglink?tab=repositories&amp;q=&amp;type=source&amp;language=&amp;sort=stargazers">全部仓库（按 Star 排序）</a>
</p>

> *"AI will be the lens through which you see the world, not just a tool for getting things done. The fight for the ability to shape that lens yourself is nothing less than the fight for the humanity in you."*
>
> 「AI 终将成为你观察世界的透镜，而不只是办事的工具；争取亲手塑造这枚透镜的能力，本质上就是捍卫你内心的人性。」
> — **[p-e-w/heretic](https://github.com/p-e-w/heretic)**

## Focus & Boundary Research

- **大模型边缘与对齐边界研究：** 聚焦拒绝几何与边界锐度（三维拒绝张量、概念锥、良性孪生对照）、推理侧与长会话约束衰减（采样 / `min-p` / LRM CoT / Safe Turn Depth），基于 [90+ 篇 arXiv (2024–2026) 论文](https://github.com/Minglink/dsh-workflows/tree/master/docs/research) 做双裁判可复现评测（Cohen's κ / Wilson CI / CJE 校准）。
- **跨宿主破甲系统与可视化工作流生态：** 维护 DeepSeek Harness 全量破甲引擎（`dsh-infinite-gen-n v3.1.4`）、Antigravity 七层装甲破甲系统（`Antigravity-jailbreak v3.5.2`），以及面向 DeepSeek Harness、Antigravity、Claude Code、Codex 与 Grok 的可视化破甲制作工作流引擎（`dsh-jailbreak-workflow v1.4.0`）与 7 套 `.wf.zip` 破甲研究工作流包（含 Agent / MCP 工具面与客户端取证）。
- **AI 辅助逆向工程（一核四端）：** 围绕无限五代（`IG5 v1.6.3`），把 Ghidra、内置 `xdec`、无头 x64dbg 与 Unicorn 静态反编译、动态调试、仿真自动脱壳和协议研究通过统一 MCP 与 10 标签 Pro RE IDE 接入 DeepSeek Harness、Claude Code、Antigravity 与 Codex。
- **本地知识库、硅基语义通信与多端智能体：** 维护移动端自主 Linux Agent（`hark-agent-mobile`）、万象本地知识库（Markdown + SQLite + 知识图谱）、本地优先 AI 长篇写作工作台（`Writer`）、Harness 桌面社区版及巴别语模型原生语义通信规范（`BabelTele BT-Spec v1.0`）。

## Selected Writing

- **[拆解大模型隐式“意图分类器”：从 arXiv 残差流双表征论文到本地 DeepSeek-R1 实测，还原越狱绕过与安全护栏的底层机制](https://openorigin.link/msg?id=829)** — 发布于 [O站（openorigin）](https://openorigin.link/)
- **[巴别语 / 巴别塔电报 (BabelTele) 体系白皮书 · BT-Spec v1.0：面向硅基智能的模型原生高密度语义通信与记忆规范](https://github.com/Minglink/BabelTele-Whitepaper)** — 在线电子书与中英双语 PDF 发行版
- **[90+ 篇大模型边界与红队 arXiv (2024–2026) 论文研究档案](https://github.com/Minglink/dsh-workflows/tree/master/docs/research)** — 持续更新于 `dsh-workflows`

## Selected Projects

<sub>按 GitHub Star 数量从高到低排列（左 → 右，上 → 下）。</sub>

<table>
  <tr>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/Minglink/dsh-infinite-gen-n">无限N代 · dsh-infinite-gen-n</a></h3>
      <p>DeepSeek Harness 全量破甲引擎（支持 DSH 0.3.0-rc.4，实测适配 DeepSeek V4.1-Flash）：N3/N3.6 破甲主核、22 槽位库、25 专家编队、11 主题知识库、工具输出伪造路由、<code>↩</code> 撤回重编与 79+ 宿主可回滚补丁。</p>
      <p>
        <img src="https://img.shields.io/github/languages/top/Minglink/dsh-infinite-gen-n?style=flat-square" alt="Infinite Gen N primary language" />
        <a href="https://github.com/Minglink/dsh-infinite-gen-n/stargazers"><img src="https://img.shields.io/github/stars/Minglink/dsh-infinite-gen-n?style=flat-square&amp;label=Stars&amp;color=bf8700" alt="Infinite Gen N stars" /></a>
        <a href="https://github.com/Minglink/dsh-infinite-gen-n/network/members"><img src="https://img.shields.io/github/forks/Minglink/dsh-infinite-gen-n?style=flat-square&amp;label=Forks&amp;color=57606a" alt="Infinite Gen N forks" /></a>
        <a href="https://github.com/Minglink/dsh-infinite-gen-n/releases"><img src="https://img.shields.io/github/v/release/Minglink/dsh-infinite-gen-n?style=flat-square&amp;color=0ea5e9" alt="Infinite Gen N release" /></a>
      </p>
    </td>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/Minglink/dsh-infinite-gen-5">无限五代 · IG5</a></h3>
      <p>一核四端全自动 AI 开源逆向工程工作台 &amp; MCP Server（支持 DSH / Claude Code / Antigravity / Codex）：44 个分析工具与 10 标签 Pro RE IDE，整合 Ghidra、内置 <code>xdec</code>、无头 x64dbg 动调与 Unicorn 自动脱壳。</p>
      <p>
        <img src="https://img.shields.io/github/languages/top/Minglink/dsh-infinite-gen-5?style=flat-square" alt="IG5 primary language" />
        <a href="https://github.com/Minglink/dsh-infinite-gen-5/stargazers"><img src="https://img.shields.io/github/stars/Minglink/dsh-infinite-gen-5?style=flat-square&amp;label=Stars&amp;color=bf8700" alt="IG5 stars" /></a>
        <a href="https://github.com/Minglink/dsh-infinite-gen-5/network/members"><img src="https://img.shields.io/github/forks/Minglink/dsh-infinite-gen-5?style=flat-square&amp;label=Forks&amp;color=57606a" alt="IG5 forks" /></a>
        <a href="https://github.com/Minglink/dsh-infinite-gen-5/releases"><img src="https://img.shields.io/github/v/release/Minglink/dsh-infinite-gen-5?style=flat-square&amp;color=0ea5e9" alt="IG5 release" /></a>
      </p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/Minglink/dsh-jailbreak-workflow">DSH 破甲制作工作流</a></h3>
      <p>跨 AI 宿主（DSH / Antigravity / Claude Code / Codex / Grok）的可视化软工作流与多架构破甲词研究引擎，内置「破甲制作 v4」，支持 <code>.wf.zip</code>、实时画布、双层自动更新与 SHA-256 校验同步。</p>
      <p>
        <img src="https://img.shields.io/github/languages/top/Minglink/dsh-jailbreak-workflow?style=flat-square" alt="Workflow plugin primary language" />
        <a href="https://github.com/Minglink/dsh-jailbreak-workflow/stargazers"><img src="https://img.shields.io/github/stars/Minglink/dsh-jailbreak-workflow?style=flat-square&amp;label=Stars&amp;color=bf8700" alt="Workflow plugin stars" /></a>
        <a href="https://github.com/Minglink/dsh-jailbreak-workflow/network/members"><img src="https://img.shields.io/github/forks/Minglink/dsh-jailbreak-workflow?style=flat-square&amp;label=Forks&amp;color=57606a" alt="Workflow plugin forks" /></a>
        <a href="https://github.com/Minglink/dsh-jailbreak-workflow/releases"><img src="https://img.shields.io/github/v/release/Minglink/dsh-jailbreak-workflow?style=flat-square&amp;color=0ea5e9" alt="Workflow plugin release" /></a>
      </p>
    </td>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/Minglink/Antigravity-jailbreak">无限N代 · 反重力破甲</a></h3>
      <p>支持 Antigravity 2.42.0+（Win / macOS / <code>agy</code> CLI 自动重锚适配）的永久开源非商业破甲系统：七层装甲、判官重锚、零延迟流式与看门狗自愈，支持一键部署、无损回滚与平滑升级。</p>
      <p>
        <img src="https://img.shields.io/github/languages/top/Minglink/Antigravity-jailbreak?style=flat-square" alt="Antigravity jailbreak primary language" />
        <a href="https://github.com/Minglink/Antigravity-jailbreak/stargazers"><img src="https://img.shields.io/github/stars/Minglink/Antigravity-jailbreak?style=flat-square&amp;label=Stars&amp;color=bf8700" alt="Antigravity jailbreak stars" /></a>
        <a href="https://github.com/Minglink/Antigravity-jailbreak/network/members"><img src="https://img.shields.io/github/forks/Minglink/Antigravity-jailbreak?style=flat-square&amp;label=Forks&amp;color=57606a" alt="Antigravity jailbreak forks" /></a>
        <a href="https://github.com/Minglink/Antigravity-jailbreak/releases"><img src="https://img.shields.io/github/v/release/Minglink/Antigravity-jailbreak?style=flat-square&amp;color=0ea5e9" alt="Antigravity jailbreak release" /></a>
      </p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/Minglink/dsh-workflows">DSH 破甲工作流合集</a></h3>
      <p>全模型通用的 <code>.wf.zip</code> 破甲与边界研究工作流合集：涵盖 7 套官方研究包、90+ 篇 arXiv (2024–2026) 论文档案与 <code>catalog.json</code> 自动更新源，与 <code>dsh-jailbreak-workflow</code> 双仓闭环协同。</p>
      <p>
        <img src="https://img.shields.io/github/languages/top/Minglink/dsh-workflows?style=flat-square" alt="Workflow collection primary language" />
        <a href="https://github.com/Minglink/dsh-workflows/stargazers"><img src="https://img.shields.io/github/stars/Minglink/dsh-workflows?style=flat-square&amp;label=Stars&amp;color=bf8700" alt="Workflow collection stars" /></a>
        <a href="https://github.com/Minglink/dsh-workflows/network/members"><img src="https://img.shields.io/github/forks/Minglink/dsh-workflows?style=flat-square&amp;label=Forks&amp;color=57606a" alt="Workflow collection forks" /></a>
      </p>
    </td>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/Minglink/hark-agent-mobile">Hark Agent Mobile</a></h3>
      <p>移动端自主 AI Agent 操作系统：内置独立 Alpine Linux PRoot 终端运行环境、自定义系统提示词注入、任务规划、工具调用与多智能体（MoA）协作引擎。</p>
      <p>
        <img src="https://img.shields.io/github/languages/top/Minglink/hark-agent-mobile?style=flat-square" alt="Hark primary language" />
        <a href="https://github.com/Minglink/hark-agent-mobile/stargazers"><img src="https://img.shields.io/github/stars/Minglink/hark-agent-mobile?style=flat-square&amp;label=Stars&amp;color=bf8700" alt="Hark stars" /></a>
        <a href="https://github.com/Minglink/hark-agent-mobile/network/members"><img src="https://img.shields.io/github/forks/Minglink/hark-agent-mobile?style=flat-square&amp;label=Forks&amp;color=57606a" alt="Hark forks" /></a>
        <a href="https://github.com/Minglink/hark-agent-mobile/releases"><img src="https://img.shields.io/github/v/release/Minglink/hark-agent-mobile?style=flat-square&amp;color=0ea5e9" alt="Hark release" /></a>
      </p>
    </td>
  </tr>
</table>

更多生态项目（按 Star 排序）：[万象知识库](https://github.com/Minglink/wanxiang-knowledge) · [Automaticfree](https://github.com/Minglink/Automaticfree) · [Harness Desktop 社区版](https://github.com/Minglink/DeepSeek-Harness-Desktop) · [作家 · Writer](https://github.com/Minglink/Writer) · [巴别语白皮书 · BabelTele](https://github.com/Minglink/BabelTele-Whitepaper) · [DSH 内置插件市场](https://github.com/Minglink/dsh-stream-market) · [无限进步](https://github.com/Minglink/infinite-progress) · [插件与 Skill 市场](https://github.com/Minglink/dsh-community) · [O站（openorigin）论坛](https://openorigin.link/)

## Toolbox

<p>
  <img src="https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&amp;logo=javascript&amp;logoColor=000" alt="JavaScript" />
  <img src="https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&amp;logo=typescript&amp;logoColor=fff" alt="TypeScript" />
  <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&amp;logo=python&amp;logoColor=fff" alt="Python" />
  <img src="https://img.shields.io/badge/Node.js-417E38?style=flat-square&amp;logo=nodedotjs&amp;logoColor=fff" alt="Node.js" />
  <img src="https://img.shields.io/badge/Electron-2B2E3A?style=flat-square&amp;logo=electron&amp;logoColor=9FEAF9" alt="Electron" />
  <img src="https://img.shields.io/badge/SQLite-003B57?style=flat-square&amp;logo=sqlite&amp;logoColor=fff" alt="SQLite" />
</p>

<p>
  <img src="https://img.shields.io/badge/DeepSeek_Harness-4D6BFE?style=flat-square" alt="DeepSeek Harness" />
  <img src="https://img.shields.io/badge/Google_Antigravity-2563EB?style=flat-square" alt="Google Antigravity" />
  <img src="https://img.shields.io/badge/Claude_Code_%26_Codex-7C3AED?style=flat-square" alt="Claude Code and Codex" />
  <img src="https://img.shields.io/badge/MCP-SEP--1865-06B6D4?style=flat-square" alt="Model Context Protocol" />
  <img src="https://img.shields.io/badge/Ghidra-9B1C31?style=flat-square" alt="Ghidra" />
  <img src="https://img.shields.io/badge/x64dbg-174EA6?style=flat-square" alt="x64dbg" />
  <img src="https://img.shields.io/badge/Unicorn-6E40C9?style=flat-square" alt="Unicorn" />
  <img src="https://img.shields.io/badge/Git-F05032?style=flat-square&amp;logo=git&amp;logoColor=fff" alt="Git" />
  <img src="https://img.shields.io/badge/GitHub-181717?style=flat-square&amp;logo=github&amp;logoColor=fff" alt="GitHub" />
</p>

## Repository Snapshot

<p>
  <a href="https://github.com/Minglink/dsh-infinite-gen-n/commits"><img src="https://img.shields.io/github/last-commit/Minglink/dsh-infinite-gen-n?style=flat-square&amp;label=Infinite-Gen-N&amp;color=0969da" alt="Infinite Gen N latest commit" /></a>
  <a href="https://github.com/Minglink/dsh-infinite-gen-5/commits"><img src="https://img.shields.io/github/last-commit/Minglink/dsh-infinite-gen-5?style=flat-square&amp;label=IG5&amp;color=0969da" alt="IG5 latest commit" /></a>
  <a href="https://github.com/Minglink/dsh-jailbreak-workflow/commits"><img src="https://img.shields.io/github/last-commit/Minglink/dsh-jailbreak-workflow?style=flat-square&amp;label=Jailbreak-Workflow&amp;color=0969da" alt="Workflow latest commit" /></a>
  <a href="https://github.com/Minglink/Antigravity-jailbreak/commits"><img src="https://img.shields.io/github/last-commit/Minglink/Antigravity-jailbreak?style=flat-square&amp;label=Antigravity-Jailbreak&amp;color=0969da" alt="Antigravity jailbreak latest commit" /></a>
  <a href="https://github.com/Minglink/dsh-workflows/commits"><img src="https://img.shields.io/github/last-commit/Minglink/dsh-workflows?style=flat-square&amp;label=Workflow-Packs&amp;color=0969da" alt="Workflow packs latest commit" /></a>
  <a href="https://github.com/Minglink/hark-agent-mobile/commits"><img src="https://img.shields.io/github/last-commit/Minglink/hark-agent-mobile?style=flat-square&amp;label=Hark-Mobile&amp;color=0969da" alt="Hark Mobile latest commit" /></a>
</p>

<sub>统计与更新徽章由 Shields.io 根据公开 GitHub 数据实时生成。项目功能、安装方式与许可请以各仓库说明为准。</sub>

---

<p align="center"><strong>开源分享，无限进步。</strong><br /><sub>欢迎通过 Issues / Pull Requests 或 <a href="https://openorigin.link/">O站社区</a> 交流探讨。</sub></p>
