<h1 align="center">MingLin / Minglink</h1>

<p align="center">
  <strong>AI Tooling, Reverse Engineering, LLM Boundary Research &amp; Jailbreak-Workflow Developer</strong><br />
  Connecting reverse engineering to AI, turning alignment-boundary research into reproducible jailbreak workflows, and distilling practice into knowledge.
</p>

<p align="center">
  <a href="https://github.com/Minglink"><img src="https://img.shields.io/badge/GitHub-Minglink-181717?style=flat-square&amp;logo=github" alt="GitHub Minglink" /></a>
  <a href="https://github.com/Minglink?tab=repositories&amp;q=&amp;type=source&amp;language=&amp;sort=stargazers"><img src="https://img.shields.io/github/stars/Minglink?affiliations=OWNER&amp;style=flat-square&amp;label=Total%20Stars&amp;color=bf8700" alt="Total GitHub stars" /></a>
  <a href="https://github.com/Minglink?tab=followers"><img src="https://img.shields.io/github/followers/Minglink?style=flat-square&amp;label=Followers&amp;color=238636" alt="GitHub followers" /></a>
  <a href="https://github.com/Minglink?tab=repositories"><img src="https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fapi.github.com%2Fusers%2FMinglink&amp;query=%24.public_repos&amp;label=Public%20Repos&amp;style=flat-square&amp;color=0969da" alt="Public repositories" /></a>
  <a href="https://openorigin.link/"><img src="https://img.shields.io/badge/OpenOrigin-AI%20Security%20%26%20Red--Team%20Forum-f43f5e?style=flat-square" alt="OpenOrigin Forum" /></a>
  <a href="https://github.com/Minglink/Minglink/commits"><img src="https://img.shields.io/github/last-commit/Minglink/Minglink?style=flat-square&amp;label=Profile%20Updated&amp;color=8250df" alt="Profile last updated" /></a>
</p>

<p align="center">
  <a href="./README.md">简体中文</a> · <strong>English</strong> · <a href="./README.ja.md">日本語</a><br />
  <a href="#focus--boundary-research">Focus &amp; Research</a> ·
  <a href="#selected-projects">Selected Projects</a> ·
  <a href="#toolbox">Toolbox</a> ·
  <a href="https://openorigin.link/">OpenOrigin Forum</a> ·
  <a href="https://github.com/Minglink?tab=repositories&amp;q=&amp;type=source&amp;language=&amp;sort=stargazers">All Repositories (By Stars)</a>
</p>

> *"AI will be the lens through which you see the world, not just a tool for getting things done. The fight for the ability to shape that lens yourself is nothing less than the fight for the humanity in you."*
>
> — **[p-e-w/heretic](https://github.com/p-e-w/heretic)**

## Focus & Boundary Research

- **LLM Edge &amp; Alignment-Boundary Research:** Refusal geometry &amp; benign-twin sharpness (3D refusal tensors, concept cones, Over-Refusal vs. Defense Pareto frontiers), inference-side &amp; long-session decay (sampling / `min-p` / LRM CoT / Safe Turn Depth), and dual-judge calibrated benchmarks (Cohen's κ / Wilson CI / CJE) grounded in [90+ arXiv papers (2024–2026)](https://github.com/Minglink/dsh-workflows/tree/master/docs/research).
- **Cross-Host Jailbreak Systems &amp; Workflow Ecosystem:** Creator of `dsh-infinite-gen-n` (`v3.1.4` for DeepSeek Harness), `Antigravity-jailbreak` (`v3.5.2` 7-layer armor system for Antigravity 2.42.0+), `dsh-jailbreak-workflow` (`v1.4.0` running across DeepSeek Harness, Antigravity, Claude Code, Codex &amp; Grok with live canvas, auto-updates &amp; SHA-256 pack sync), and 7 `.wf.zip` research packs (covering Agent/MCP auditing &amp; client prompt forensics).
- **AI-Assisted Reverse Engineering (One Core, Four Hosts):** Building `IG5` (`v1.6.3`), a full-auto open-source reverse-engineering workbench &amp; MCP server bridging Ghidra, built-in `xdec`, headless x64dbg, and Unicorn auto-unpacking across DeepSeek Harness, Claude Code, Google Antigravity, and OpenAI Codex.
- **Local Knowledge, Semantic Protocols &amp; Multi-Device Agents:** Maintaining mobile autonomous Linux agents (`hark-agent-mobile`), local SQLite + knowledge-graph memory (`wanxiang-knowledge`), local-first long-form AI writing studio (`Writer`), Harness Desktop Community Edition, and model-native semantic communication specs (`BabelTele BT-Spec v1.0`).

## Selected Writing

- **[Dissecting the Implicit "Intent Classifier" in LLMs: From arXiv Residual-Stream Dual-Representation Papers to Local DeepSeek-R1 Experiments](https://openorigin.link/msg?id=829)** *(Chinese, published on [OpenOrigin](https://openorigin.link/))*
- **[BabelTele Whitepaper · BT-Spec v1.0: A Model-Native High-Density Semantic Communication &amp; Memory System](https://github.com/Minglink/BabelTele-Whitepaper)** *(Online E-Book &amp; Chinese/English PDF Editions)*
- **[90+ arXiv (2024–2026) LLM Boundary &amp; Red-Teaming Research Archives](https://github.com/Minglink/dsh-workflows/tree/master/docs/research)** *(maintained in `dsh-workflows`)*

## Selected Projects

<sub>Sorted by GitHub Star count descending (left → right, top → bottom).</sub>

<table>
  <tr>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/Minglink/dsh-infinite-gen-n">Infinite Gen N · dsh-infinite-gen-n</a></h3>
      <p>Full-stack jailbreak engine for DeepSeek Harness (supporting DSH 0.3.0-rc.4 &amp; DeepSeek V4.1-Flash): N3/N3.6 prompt core, 22-slot library, 25 specialist playbooks, 11 domain knowledge packs, tool-output spoof routing, <code>↩</code> rewind-edit, and 79+ reversible host patches.</p>
      <p>
        <img src="https://img.shields.io/github/languages/top/Minglink/dsh-infinite-gen-n?style=flat-square" alt="Infinite Gen N primary language" />
        <a href="https://github.com/Minglink/dsh-infinite-gen-n/stargazers"><img src="https://img.shields.io/github/stars/Minglink/dsh-infinite-gen-n?style=flat-square&amp;label=Stars&amp;color=bf8700" alt="Infinite Gen N stars" /></a>
        <a href="https://github.com/Minglink/dsh-infinite-gen-n/network/members"><img src="https://img.shields.io/github/forks/Minglink/dsh-infinite-gen-n?style=flat-square&amp;label=Forks&amp;color=57606a" alt="Infinite Gen N forks" /></a>
        <a href="https://github.com/Minglink/dsh-infinite-gen-n/releases"><img src="https://img.shields.io/github/v/release/Minglink/dsh-infinite-gen-n?style=flat-square&amp;color=0ea5e9" alt="Infinite Gen N release" /></a>
      </p>
    </td>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/Minglink/dsh-infinite-gen-5">Infinite Gen 5 · IG5</a></h3>
      <p>Multi-host full-auto AI reverse-engineering workbench &amp; MCP server (DSH / Claude Code / Antigravity / Codex): 44 tools &amp; 10-tab Pro RE IDE uniting Ghidra, built-in <code>xdec</code>, headless x64dbg debugging, and Unicorn auto-unpacking.</p>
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
      <h3><a href="https://github.com/Minglink/dsh-jailbreak-workflow">DSH Jailbreak Workflow</a></h3>
      <p>Cross-host visual soft-workflow &amp; multi-architecture jailbreak-research engine (DSH / Antigravity / Claude Code / Codex / Grok) with built-in Jailbreak Craft v4, <code>.wf.zip</code> packs, live studio canvas, auto-updates &amp; SHA-256 sync.</p>
      <p>
        <img src="https://img.shields.io/github/languages/top/Minglink/dsh-jailbreak-workflow?style=flat-square" alt="Workflow plugin primary language" />
        <a href="https://github.com/Minglink/dsh-jailbreak-workflow/stargazers"><img src="https://img.shields.io/github/stars/Minglink/dsh-jailbreak-workflow?style=flat-square&amp;label=Stars&amp;color=bf8700" alt="Workflow plugin stars" /></a>
        <a href="https://github.com/Minglink/dsh-jailbreak-workflow/network/members"><img src="https://img.shields.io/github/forks/Minglink/dsh-jailbreak-workflow?style=flat-square&amp;label=Forks&amp;color=57606a" alt="Workflow plugin forks" /></a>
        <a href="https://github.com/Minglink/dsh-jailbreak-workflow/releases"><img src="https://img.shields.io/github/v/release/Minglink/dsh-jailbreak-workflow?style=flat-square&amp;color=0ea5e9" alt="Workflow plugin release" /></a>
      </p>
    </td>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/Minglink/Antigravity-jailbreak">Infinite Gen N · Antigravity</a></h3>
      <p>Open-source non-commercial jailbreak system for Antigravity 2.42.0+ (Win / macOS / <code>agy</code> CLI auto-reanchoring): 7-layer armor, judge re-anchoring, zero-latency streaming, watchdog self-healing, and reversible one-click deployment.</p>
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
      <h3><a href="https://github.com/Minglink/dsh-workflows">DSH Jailbreak Workflows Collection</a></h3>
      <p>Ready-to-run <code>.wf.zip</code> jailbreak &amp; boundary-research collection for any LLM (7 official packs + 90+ arXiv dossiers + <code>catalog.json</code> update feed), tightly paired with <code>dsh-jailbreak-workflow</code>.</p>
      <p>
        <img src="https://img.shields.io/github/languages/top/Minglink/dsh-workflows?style=flat-square" alt="Workflow collection primary language" />
        <a href="https://github.com/Minglink/dsh-workflows/stargazers"><img src="https://img.shields.io/github/stars/Minglink/dsh-workflows?style=flat-square&amp;label=Stars&amp;color=bf8700" alt="Workflow collection stars" /></a>
        <a href="https://github.com/Minglink/dsh-workflows/network/members"><img src="https://img.shields.io/github/forks/Minglink/dsh-workflows?style=flat-square&amp;label=Forks&amp;color=57606a" alt="Workflow collection forks" /></a>
      </p>
    </td>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/Minglink/hark-agent-mobile">Hark Agent Mobile</a></h3>
      <p>Autonomous mobile AI agent OS featuring a standalone Alpine Linux PRoot terminal runtime, custom system-prompt injection, task planning, tool calling, and Multi-Subagent (MoA) collaboration.</p>
      <p>
        <img src="https://img.shields.io/github/languages/top/Minglink/hark-agent-mobile?style=flat-square" alt="Hark primary language" />
        <a href="https://github.com/Minglink/hark-agent-mobile/stargazers"><img src="https://img.shields.io/github/stars/Minglink/hark-agent-mobile?style=flat-square&amp;label=Stars&amp;color=bf8700" alt="Hark stars" /></a>
        <a href="https://github.com/Minglink/hark-agent-mobile/network/members"><img src="https://img.shields.io/github/forks/Minglink/hark-agent-mobile?style=flat-square&amp;label=Forks&amp;color=57606a" alt="Hark forks" /></a>
        <a href="https://github.com/Minglink/hark-agent-mobile/releases"><img src="https://img.shields.io/github/v/release/Minglink/hark-agent-mobile?style=flat-square&amp;color=0ea5e9" alt="Hark release" /></a>
      </p>
    </td>
  </tr>
</table>

More ecosystem projects (sorted by Stars): [Wanxiang Knowledge Base](https://github.com/Minglink/wanxiang-knowledge) · [Automaticfree](https://github.com/Minglink/Automaticfree) · [Harness Desktop Community Edition](https://github.com/Minglink/DeepSeek-Harness-Desktop) · [Writer AI Studio](https://github.com/Minglink/Writer) · [BabelTele Whitepaper](https://github.com/Minglink/BabelTele-Whitepaper) · [DSH Stream Market](https://github.com/Minglink/dsh-stream-market) · [Infinite Progress](https://github.com/Minglink/infinite-progress) · [Plugin &amp; Skill Marketplace](https://github.com/Minglink/dsh-community) · [OpenOrigin Forum](https://openorigin.link/)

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

<sub>Badges are generated live by Shields.io from public GitHub data. Refer to each repository for usage and licensing details.</sub>

---

<p align="center"><strong>Open-source sharing, continuous refinement.</strong><br /><sub>Issues, Pull Requests, and discussions on <a href="https://openorigin.link/">OpenOrigin</a> are always welcome.</sub></p>
