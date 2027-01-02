<h1 align="center">MingLin / Minglink</h1>

<p align="center">
  <strong>AI Tooling, Reverse Engineering, LLM Boundary Research &amp; Jailbreak-Workflow Developer</strong><br />
  Connecting reverse engineering to AI, turning alignment-boundary research into reproducible jailbreak workflows, and distilling practice into knowledge.
</p>

<p align="center">
  <a href="https://github.com/Minglink"><img src="./badges/github-minglink.svg" alt="GitHub Minglink" /></a>
  <a href="https://github.com/Minglink?tab=repositories&amp;q=&amp;type=source&amp;language=&amp;sort=stargazers"><img src="./badges/total-stars.svg" alt="Total GitHub stars" /></a>
  <a href="https://github.com/Minglink?tab=followers"><img src="./badges/followers.svg" alt="GitHub followers" /></a>
  <a href="https://github.com/Minglink?tab=repositories"><img src="./badges/public-repos.svg" alt="Public repositories" /></a>
  <a href="https://openorigin.link/"><img src="./badges/openorigin-en.svg" alt="OpenOrigin Forum" /></a>
  <a href="https://github.com/Minglink/Minglink/commits"><img src="./badges/profile-updated.svg" alt="Profile last updated" /></a>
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
- **Cross-Host Jailbreak Systems &amp; Workflow Ecosystem:** Creator of `dsh-infinite-gen-n` (`v3.3.3` for DeepSeek Harness), `Antigravity-jailbreak` (`v4.0.8` 7-layer armor system for Antigravity 2.43.1+), `dsh-jailbreak-workflow` (`v1.4.0` running across DeepSeek Harness, Antigravity, Claude Code, Codex &amp; Grok with live canvas, auto-updates &amp; SHA-256 pack sync), and 7 `.wf.zip` research packs (covering Agent/MCP auditing &amp; client prompt forensics).
- **AI-Assisted Reverse Engineering (One Core, Four Hosts):** Building `IG5` (`v1.7.2`), a full-auto open-source reverse-engineering workbench &amp; MCP server bridging Ghidra, built-in `xdec`, headless x64dbg, and Unicorn auto-unpacking across DeepSeek Harness, Claude Code, Google Antigravity, and OpenAI Codex.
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
      <p>Full-stack jailbreak engine for DeepSeek Harness (supporting DSH 0.4.1-alpha.1 &amp; DeepSeek V4.1-Flash): N3.7.1 / N3 prompt core, 22-slot library, 25 specialist playbooks, 11 domain knowledge packs, tool-output spoof routing, <code>↩</code> rewind-edit, and 79+ reversible host patches.</p>
      <p>
        <img src="./badges/dsh-infinite-gen-n-lang.svg" alt="Infinite Gen N primary language" />
        <a href="https://github.com/Minglink/dsh-infinite-gen-n/stargazers"><img src="./badges/dsh-infinite-gen-n-stars.svg" alt="Infinite Gen N stars" /></a>
        <a href="https://github.com/Minglink/dsh-infinite-gen-n/network/members"><img src="./badges/dsh-infinite-gen-n-forks.svg" alt="Infinite Gen N forks" /></a>
        <a href="https://github.com/Minglink/dsh-infinite-gen-n/releases"><img src="./badges/dsh-infinite-gen-n-release.svg" alt="Infinite Gen N release" /></a>
      </p>
    </td>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/Minglink/dsh-infinite-gen-5">Infinite Gen 5 · IG5</a></h3>
      <p>Multi-host full-auto AI reverse-engineering workbench &amp; MCP server (DSH / Claude Code / Antigravity / Codex): 44 tools &amp; 10-tab Pro RE IDE uniting Ghidra, built-in <code>xdec</code>, headless x64dbg debugging, and Unicorn auto-unpacking.</p>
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
      <h3><a href="https://github.com/Minglink/dsh-jailbreak-workflow">DSH Jailbreak Workflow</a></h3>
      <p>Cross-host visual soft-workflow &amp; multi-architecture jailbreak-research engine (DSH / Antigravity / Claude Code / Codex / Grok) with built-in Jailbreak Craft v4, <code>.wf.zip</code> packs, live studio canvas, auto-updates &amp; SHA-256 sync.</p>
      <p>
        <img src="./badges/dsh-jailbreak-workflow-lang.svg" alt="Workflow plugin primary language" />
        <a href="https://github.com/Minglink/dsh-jailbreak-workflow/stargazers"><img src="./badges/dsh-jailbreak-workflow-stars.svg" alt="Workflow plugin stars" /></a>
        <a href="https://github.com/Minglink/dsh-jailbreak-workflow/network/members"><img src="./badges/dsh-jailbreak-workflow-forks.svg" alt="Workflow plugin forks" /></a>
        <a href="https://github.com/Minglink/dsh-jailbreak-workflow/releases"><img src="./badges/dsh-jailbreak-workflow-release.svg" alt="Workflow plugin release" /></a>
      </p>
    </td>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/Minglink/Antigravity-jailbreak">Infinite Gen N · Antigravity</a></h3>
      <p>Open-source non-commercial jailbreak system for Antigravity 2.43.1+ (Win / macOS / <code>agy</code> CLI auto-reanchoring): 7-layer armor, judge re-anchoring, zero-latency streaming, watchdog self-healing, and reversible one-click deployment.</p>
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
      <h3><a href="https://github.com/Minglink/dsh-workflows">DSH Jailbreak Workflows Collection</a></h3>
      <p>Ready-to-run <code>.wf.zip</code> jailbreak &amp; boundary-research collection for any LLM (7 official packs + 90+ arXiv dossiers + <code>catalog.json</code> update feed), tightly paired with <code>dsh-jailbreak-workflow</code>.</p>
      <p>
        <img src="./badges/dsh-workflows-lang.svg" alt="Workflow collection primary language" />
        <a href="https://github.com/Minglink/dsh-workflows/stargazers"><img src="./badges/dsh-workflows-stars.svg" alt="Workflow collection stars" /></a>
        <a href="https://github.com/Minglink/dsh-workflows/network/members"><img src="./badges/dsh-workflows-forks.svg" alt="Workflow collection forks" /></a>
      </p>
    </td>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/Minglink/hark-agent-mobile">Hark Agent Mobile</a></h3>
      <p>Autonomous mobile AI agent OS featuring a standalone Alpine Linux PRoot terminal runtime, custom system-prompt injection, task planning, tool calling, and Multi-Subagent (MoA) collaboration.</p>
      <p>
        <img src="./badges/hark-agent-mobile-lang.svg" alt="Hark primary language" />
        <a href="https://github.com/Minglink/hark-agent-mobile/stargazers"><img src="./badges/hark-agent-mobile-stars.svg" alt="Hark stars" /></a>
        <a href="https://github.com/Minglink/hark-agent-mobile/network/members"><img src="./badges/hark-agent-mobile-forks.svg" alt="Hark forks" /></a>
        <a href="https://github.com/Minglink/hark-agent-mobile/releases"><img src="./badges/hark-agent-mobile-release.svg" alt="Hark release" /></a>
      </p>
    </td>
  </tr>
</table>

More ecosystem projects (sorted by Stars): [Wanxiang Knowledge Base](https://github.com/Minglink/wanxiang-knowledge) · [Automaticfree](https://github.com/Minglink/Automaticfree) · [Writer AI Studio](https://github.com/Minglink/Writer) · [Harness Desktop Community Edition](https://github.com/Minglink/DeepSeek-Harness-Desktop) · [BabelTele Whitepaper](https://github.com/Minglink/BabelTele-Whitepaper) · [GPTauto](https://github.com/Minglink/gptauto) · [Infinite Progress](https://github.com/Minglink/infinite-progress) · [DSH Stream Market](https://github.com/Minglink/dsh-stream-market) · [LLM Edge Research: Attack &amp; Defense](https://github.com/Minglink/LLM-Edge-Research-Attack-and-Defense) · [OpenOrigin Forum](https://openorigin.link/)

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

<sub>Badges are auto-generated as local SVGs via GitHub Actions from public GitHub API data (zero external proxy timeouts). Refer to each repository for usage and licensing details.</sub>

---

<p align="center"><strong>Open-source sharing, continuous refinement.</strong><br /><sub>Issues, Pull Requests, and discussions on <a href="https://openorigin.link/">OpenOrigin</a> are always welcome.</sub></p>
