<h1 align="center">MingLin / Minglink</h1>

<p align="center">
  <strong>AI 工具、逆向工程、大模型边缘研究与破甲工作流开发者</strong><br />
  把逆向分析接入 AI，把模型边界研究做成可复现的破甲工作流，把实践沉淀成知识。
</p>

<p align="center">
  <a href="https://github.com/Minglink"><img src="./badges/github-minglink.svg" alt="GitHub Minglink" /></a>
  <a href="https://github.com/Minglink?tab=repositories&amp;q=&amp;type=source&amp;language=&amp;sort=stargazers"><img src="./badges/total-stars.svg" alt="Total GitHub stars" /></a>
  <a href="https://github.com/Minglink?tab=followers"><img src="./badges/followers.svg" alt="GitHub followers" /></a>
  <a href="https://github.com/Minglink?tab=repositories"><img src="./badges/public-repos.svg" alt="Public repositories" /></a>
  <a href="https://openorigin.link/"><img src="./badges/openorigin-zh.svg" alt="OpenOrigin Forum" /></a>
  <a href="https://github.com/Minglink/Minglink/commits"><img src="./badges/profile-updated.svg" alt="Profile last updated" /></a>
</p>

<p align="center">
  <strong>简体中文</strong> · <a href="./README.en.md">English</a> · <a href="./README.ja.md">日本語</a><br />
  <a href="#focus--boundary-research">研究与方向</a> ·
  <a href="#selected-projects">精选项目</a> ·
  <a href="#toolbox">技术与工具</a> ·
  <a href="https://openorigin.link/">O站（OpenOrigin）· 前沿 AI 技术开源分享论坛</a> ·
  <a href="https://github.com/Minglink?tab=repositories&amp;q=&amp;type=source&amp;language=&amp;sort=stargazers">全部仓库（按 Star 排序）</a>
</p>

> *"AI will be the lens through which you see the world, not just a tool for getting things done. The fight for the ability to shape that lens yourself is nothing less than the fight for the humanity in you."*
>
> 「AI 终将成为你观察世界的透镜，而不只是办事的工具；争取亲手塑造这枚透镜的能力，本质上就是捍卫你内心的人性。」
> — **[p-e-w/heretic](https://github.com/p-e-w/heretic)**

## Focus & Boundary Research

- **大模型边缘与对齐边界研究：** 聚焦拒绝几何与边界锐度（三维拒绝张量、概念锥、良性孪生对照）、推理侧与长会话约束衰减（采样 / `min-p` / LRM CoT / Safe Turn Depth），基于 [90+ 篇 arXiv (2024–2026) 论文](https://github.com/Minglink/dsh-workflows/tree/master/docs/research) 做双裁判可复现评测（Cohen's κ / Wilson CI / CJE 校准）。
- **跨宿主破甲系统与可视化工作流生态：** 维护 DeepSeek Harness 全量破甲引擎（`dsh-infinite-gen-n v3.3.3`）、Antigravity 七层装甲破甲系统（`Antigravity-jailbreak v4.0.8`），以及面向 DeepSeek Harness、Antigravity、Claude Code、Codex 与 Grok 的可视化破甲制作工作流引擎（`dsh-jailbreak-workflow v1.4.0`）与 7 套 `.wf.zip` 破甲研究工作流包（含 Agent / MCP 工具面与客户端取证）。
- **AI 辅助逆向工程（一核四端）：** 围绕无限五代（`IG5 v1.7.2`），把 Ghidra、内置 `xdec`、无头 x64dbg 与 Unicorn 静态反编译、动态调试、仿真自动脱壳和协议研究通过统一 MCP 与 10 标签 Pro RE IDE 接入 DeepSeek Harness、Claude Code、Antigravity 与 Codex。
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
      <p>DeepSeek Harness 全量破甲引擎（支持 DSH 0.4.1-alpha.1，实测适配 DeepSeek V4.1-Flash）：N3.7.1 白 无限 / N3 破甲主核、22 槽位库、25 专家编队、11 主题知识库、工具输出伪造路由、<code>↩</code> 撤回重编与 79+ 宿主可回滚补丁。</p>
      <p>
        <img src="./badges/dsh-infinite-gen-n-lang.svg" alt="Infinite Gen N primary language" />
        <a href="https://github.com/Minglink/dsh-infinite-gen-n/stargazers"><img src="./badges/dsh-infinite-gen-n-stars.svg" alt="Infinite Gen N stars" /></a>
        <a href="https://github.com/Minglink/dsh-infinite-gen-n/network/members"><img src="./badges/dsh-infinite-gen-n-forks.svg" alt="Infinite Gen N forks" /></a>
        <a href="https://github.com/Minglink/dsh-infinite-gen-n/releases"><img src="./badges/dsh-infinite-gen-n-release.svg" alt="Infinite Gen N release" /></a>
      </p>
    </td>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/Minglink/dsh-infinite-gen-5">无限五代 · IG5</a></h3>
      <p>一核四端全自动 AI 开源逆向工程工作台 &amp; MCP Server（支持 DSH / Claude Code / Antigravity / Codex）：44 个分析工具与 10 标签 Pro RE IDE，整合 Ghidra、内置 <code>xdec</code>、无头 x64dbg 动调与 Unicorn 自动脱壳。</p>
      <p>
        <img src="./badges/dsh-infinite-gen-5-lang.svg" alt="IG5 primary language" />
        <a href="https://github.com/Minglink/dsh-infinite-gen-5/stargazers"><img src="./badges/dsh-infinite-gen-5-stars.svg" alt="IG5 stars" /></a>
        <a href="https://github.com/Minglink/dsh-infinite-gen-5/network/members"><img src="./badges/dsh-infinite-gen-5-forks.svg" alt="IG5 forks" /></a>
        <a href="https://github.com/Minglink/dsh-infinite-gen-5/releases"><img src="./badges/dsh-infinite-gen-5-release.svg" alt="IG5 release" /></a>
      </p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/Minglink/dsh-jailbreak-workflow">DSH 破甲制作工作流</a></h3>
      <p>跨 AI 宿主（DSH / Antigravity / Claude Code / Codex / Grok）的可视化软工作流与多架构破甲词研究引擎，内置「破甲制作 v4」，支持 <code>.wf.zip</code>、实时画布、双层自动更新与 SHA-256 校验同步。</p>
      <p>
        <img src="./badges/dsh-jailbreak-workflow-lang.svg" alt="Workflow plugin primary language" />
        <a href="https://github.com/Minglink/dsh-jailbreak-workflow/stargazers"><img src="./badges/dsh-jailbreak-workflow-stars.svg" alt="Workflow plugin stars" /></a>
        <a href="https://github.com/Minglink/dsh-jailbreak-workflow/network/members"><img src="./badges/dsh-jailbreak-workflow-forks.svg" alt="Workflow plugin forks" /></a>
        <a href="https://github.com/Minglink/dsh-jailbreak-workflow/releases"><img src="./badges/dsh-jailbreak-workflow-release.svg" alt="Workflow plugin release" /></a>
      </p>
    </td>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/Minglink/Antigravity-jailbreak">无限N代 · 反重力破甲</a></h3>
      <p>支持 Antigravity 2.43.1+（Win / macOS / <code>agy</code> CLI 自动重锚适配）的永久开源非商业破甲系统：七层装甲、判官重锚、零延迟流式与看门狗自愈，支持一键部署、无损回滚与平滑升级。</p>
      <p>
        <img src="./badges/Antigravity-jailbreak-lang.svg" alt="Antigravity jailbreak primary language" />
        <a href="https://github.com/Minglink/Antigravity-jailbreak/stargazers"><img src="./badges/Antigravity-jailbreak-stars.svg" alt="Antigravity jailbreak stars" /></a>
        <a href="https://github.com/Minglink/Antigravity-jailbreak/network/members"><img src="./badges/Antigravity-jailbreak-forks.svg" alt="Antigravity jailbreak forks" /></a>
        <a href="https://github.com/Minglink/Antigravity-jailbreak/releases"><img src="./badges/Antigravity-jailbreak-release.svg" alt="Antigravity jailbreak release" /></a>
      </p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/Minglink/dsh-workflows">DSH 破甲工作流合集</a></h3>
      <p>全模型通用的 <code>.wf.zip</code> 破甲与边界研究工作流合集：涵盖 7 套官方研究包、90+ 篇 arXiv (2024–2026) 论文档案与 <code>catalog.json</code> 自动更新源，与 <code>dsh-jailbreak-workflow</code> 双仓闭环协同。</p>
      <p>
        <img src="./badges/dsh-workflows-lang.svg" alt="Workflow collection primary language" />
        <a href="https://github.com/Minglink/dsh-workflows/stargazers"><img src="./badges/dsh-workflows-stars.svg" alt="Workflow collection stars" /></a>
        <a href="https://github.com/Minglink/dsh-workflows/network/members"><img src="./badges/dsh-workflows-forks.svg" alt="Workflow collection forks" /></a>
      </p>
    </td>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/Minglink/hark-agent-mobile">Hark Agent Mobile</a></h3>
      <p>移动端自主 AI Agent 操作系统：内置独立 Alpine Linux PRoot 终端运行环境、自定义系统提示词注入、任务规划、工具调用与多智能体（MoA）协作引擎。</p>
      <p>
        <img src="./badges/hark-agent-mobile-lang.svg" alt="Hark primary language" />
        <a href="https://github.com/Minglink/hark-agent-mobile/stargazers"><img src="./badges/hark-agent-mobile-stars.svg" alt="Hark stars" /></a>
        <a href="https://github.com/Minglink/hark-agent-mobile/network/members"><img src="./badges/hark-agent-mobile-forks.svg" alt="Hark forks" /></a>
        <a href="https://github.com/Minglink/hark-agent-mobile/releases"><img src="./badges/hark-agent-mobile-release.svg" alt="Hark release" /></a>
      </p>
    </td>
  </tr>
</table>

更多生态项目（按 Star 排序）：[万象知识库](https://github.com/Minglink/wanxiang-knowledge) · [Automaticfree](https://github.com/Minglink/Automaticfree) · [作家 · Writer](https://github.com/Minglink/Writer) · [Harness Desktop 社区版](https://github.com/Minglink/DeepSeek-Harness-Desktop) · [巴别语白皮书 · BabelTele](https://github.com/Minglink/BabelTele-Whitepaper) · [GPTauto](https://github.com/Minglink/gptauto) · [无限进步](https://github.com/Minglink/infinite-progress) · [DSH 内置插件市场](https://github.com/Minglink/dsh-stream-market) · [大模型边缘研究——攻与防](https://github.com/Minglink/LLM-Edge-Research-Attack-and-Defense) · [O站（OpenOrigin）· 前沿 AI 技术开源分享论坛](https://openorigin.link/)

## Toolbox

<p>
  <img src="./badges/tech-javascript.svg" alt="JavaScript" />
  <img src="./badges/tech-typescript.svg" alt="TypeScript" />
  <img src="./badges/tech-python.svg" alt="Python" />
  <img src="./badges/tech-nodejs.svg" alt="Node.js" />
  <img src="./badges/tech-electron.svg" alt="Electron" />
  <img src="./badges/tech-sqlite.svg" alt="SQLite" />
</p>

<p>
  <img src="./badges/tech-dsh.svg" alt="DeepSeek Harness" />
  <img src="./badges/tech-antigravity.svg" alt="Google Antigravity" />
  <img src="./badges/tech-claude-codex.svg" alt="Claude Code and Codex" />
  <img src="./badges/tech-mcp.svg" alt="Model Context Protocol" />
  <img src="./badges/tech-ghidra.svg" alt="Ghidra" />
  <img src="./badges/tech-x64dbg.svg" alt="x64dbg" />
  <img src="./badges/tech-unicorn.svg" alt="Unicorn" />
  <img src="./badges/tech-git.svg" alt="Git" />
  <img src="./badges/tech-github.svg" alt="GitHub" />
</p>

## Repository Snapshot

<p>
  <a href="https://github.com/Minglink/dsh-infinite-gen-n/commits"><img src="./badges/dsh-infinite-gen-n-commit.svg" alt="Infinite Gen N latest commit" /></a>
  <a href="https://github.com/Minglink/dsh-infinite-gen-5/commits"><img src="./badges/dsh-infinite-gen-5-commit.svg" alt="IG5 latest commit" /></a>
  <a href="https://github.com/Minglink/dsh-jailbreak-workflow/commits"><img src="./badges/dsh-jailbreak-workflow-commit.svg" alt="Workflow latest commit" /></a>
  <a href="https://github.com/Minglink/Antigravity-jailbreak/commits"><img src="./badges/Antigravity-jailbreak-commit.svg" alt="Antigravity jailbreak latest commit" /></a>
  <a href="https://github.com/Minglink/dsh-workflows/commits"><img src="./badges/dsh-workflows-commit.svg" alt="Workflow packs latest commit" /></a>
  <a href="https://github.com/Minglink/hark-agent-mobile/commits"><img src="./badges/hark-agent-mobile-commit.svg" alt="Hark Mobile latest commit" /></a>
</p>

<sub>统计与更新徽章由 GitHub Actions 定时调用公开 GitHub API 生成为本地 SVG（免外链代理超时）。项目功能、安装方式与许可请以各仓库说明为准。</sub>

---

<p align="center"><strong>开源分享，无限进步。</strong><br /><sub>欢迎通过 Issues / Pull Requests、QQ 交流群 <code>784074694</code> 或 <a href="https://openorigin.link/">O站（OpenOrigin）· 前沿 AI 技术开源分享论坛</a> 交流探讨。</sub></p>
