<h1 align="center">MingLin / Minglink</h1>

<p align="center">
  <strong>AI ツール・リバースエンジニアリング・LLM 境界研究・破甲ワークフロー開発者</strong><br />
  逆解析を AI に接続し、モデル境界研究を再現可能な破甲ワークフローへ落とし込み、実践知を蓄積します。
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
  <a href="./README.md">简体中文</a> · <a href="./README.en.md">English</a> · <strong>日本語</strong><br />
  <a href="#focus--boundary-research">研究と注力分野</a> ·
  <a href="#selected-projects">主要プロジェクト</a> ·
  <a href="#toolbox">技術スタック</a> ·
  <a href="https://openorigin.link/">OpenOrigin フォーラム</a> ·
  <a href="https://github.com/Minglink?tab=repositories&amp;q=&amp;type=source&amp;language=&amp;sort=stargazers">全リポジトリ（Star 順）</a>
</p>

> *"AI will be the lens through which you see the world, not just a tool for getting things done. The fight for the ability to shape that lens yourself is nothing less than the fight for the humanity in you."*
>
> 「AI は単なる作業道具ではなく、世界を見るためのレンズになる。そのレンズを自らの手で形づくる自由を守ることこそ、人間性そのものを守る戦いだ。」
> — **[p-e-w/heretic](https://github.com/p-e-w/heretic)**

## Focus & Boundary Research

- **LLM エッジ・アライメント境界研究：** 拒否ジオメトリと境界鋭度（3 次元拒否テンソル・コンセプトコーン・良性ツイン対照）、推論設定・長会話での制約減衰（サンプリング / `min-p` / LRM CoT / Safe Turn Depth）、および [90 本以上の arXiv 論文（2024–2026）](https://github.com/Minglink/dsh-workflows/tree/master/docs/research) に基づく二重ジャッジ再現評価（Cohen's κ / Wilson CI / CJE 校正）。
- **クロスホスト破甲システム &amp; ワークフロー連携：** DeepSeek Harness 向け破甲エンジン（`dsh-infinite-gen-n v3.1.4`）、Antigravity 向け 7 層アーマー破甲システム（`Antigravity-jailbreak v3.5.2`）、および DeepSeek Harness / Antigravity / Claude Code / Codex / Grok 対応の可視化破甲ワークフローエンジン（`dsh-jailbreak-workflow v1.4.0`）と公式 7 パック（`.wf.zip`、Agent/MCP 監査・クライアント解析含む）を保守。
- **AI 支援リバースエンジニアリング（1 コア 4 ホスト）：** 無限五代（`IG5 v1.6.3`）を中心に、Ghidra・内蔵 `xdec`・ヘッドレス x64dbg・Unicorn 自動アンパックを統合 MCP と 10 タブ Pro RE IDE で DeepSeek Harness / Claude Code / Antigravity / Codex へ接続。
- **ローカルナレッジ・意味通信規格 &amp; マルチデバイスエージェント：** モバイル自律 Linux エージェント（`hark-agent-mobile`）、万象ナレッジベース（SQLite＋ナレッジグラフ）、ローカルファースト長編執筆 AI スタジオ（`Writer`）、Harness Desktop コミュニティ版、およびモデルネイティブ高密度意味通信仕様（`BabelTele BT-Spec v1.0`）を開発。

## Selected Writing

- **[LLM 内部の暗黙的「意図分類器」を解体する：arXiv 残差ストリーム二重表現論文からローカル DeepSeek-R1 実測まで、安全ガードレールと境界挙動のメカニズムを検証](https://openorigin.link/msg?id=829)**（中国語・[OpenOrigin](https://openorigin.link/) 掲載）
- **[BabelTele ホワイトペーパー · BT-Spec v1.0：モデルネイティブ高密度意味通信・メモリ仕様](https://github.com/Minglink/BabelTele-Whitepaper)**（オンライン電子書籍＋中英 PDF 版）
- **[90 本以上の LLM 境界・レッドチーム arXiv（2024–2026）論文アーカイブ](https://github.com/Minglink/dsh-workflows/tree/master/docs/research)**（`dsh-workflows` にて継続更新）

## Selected Projects

<sub>GitHub Star 数の多い順（左 → 右、上 → 下）に並べています。</sub>

<table>
  <tr>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/Minglink/dsh-infinite-gen-n">無限N代 · dsh-infinite-gen-n</a></h3>
      <p>DeepSeek Harness 向けフルスタック破甲エンジン（DSH 0.3.0-rc.4・DeepSeek V4.1-Flash 実測対応）：N3/N3.6 コア、22 スロット、25 エキスパート編隊、11 分野ナレッジ、ツール出力スプーフィング、<code>↩</code> 取り消し再編集、79+ 可逆ホストパッチを搭載。</p>
      <p>
        <img src="https://img.shields.io/github/languages/top/Minglink/dsh-infinite-gen-n?style=flat-square" alt="Infinite Gen N primary language" />
        <a href="https://github.com/Minglink/dsh-infinite-gen-n/stargazers"><img src="https://img.shields.io/github/stars/Minglink/dsh-infinite-gen-n?style=flat-square&amp;label=Stars&amp;color=bf8700" alt="Infinite Gen N stars" /></a>
        <a href="https://github.com/Minglink/dsh-infinite-gen-n/network/members"><img src="https://img.shields.io/github/forks/Minglink/dsh-infinite-gen-n?style=flat-square&amp;label=Forks&amp;color=57606a" alt="Infinite Gen N forks" /></a>
        <a href="https://github.com/Minglink/dsh-infinite-gen-n/releases"><img src="https://img.shields.io/github/v/release/Minglink/dsh-infinite-gen-n?style=flat-square&amp;color=0ea5e9" alt="Infinite Gen N release" /></a>
      </p>
    </td>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/Minglink/dsh-infinite-gen-5">無限五代 · IG5</a></h3>
      <p>1 コア 4 ホスト対応のフルオート AI リバースエンジニアリングワークベンチ &amp; MCP サーバー（DSH / Claude Code / Antigravity / Codex）：44 解析ツールと 10 タブ Pro RE IDE により Ghidra・内蔵 <code>xdec</code>・ヘッドレス x64dbg・Unicorn 自動アンパックを統合。</p>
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
      <h3><a href="https://github.com/Minglink/dsh-jailbreak-workflow">DSH 破甲ワークフロー</a></h3>
      <p>クロスホスト対応（DSH / Antigravity / Claude Code / Codex / Grok）の可視化ソフトワークフロー・多アーキテクチャ破甲研究エンジン。「破甲制作 v4」内蔵、<code>.wf.zip</code>・ライブキャンバス・二層自動更新・SHA-256 検証同期に対応。</p>
      <p>
        <img src="https://img.shields.io/github/languages/top/Minglink/dsh-jailbreak-workflow?style=flat-square" alt="Workflow plugin primary language" />
        <a href="https://github.com/Minglink/dsh-jailbreak-workflow/stargazers"><img src="https://img.shields.io/github/stars/Minglink/dsh-jailbreak-workflow?style=flat-square&amp;label=Stars&amp;color=bf8700" alt="Workflow plugin stars" /></a>
        <a href="https://github.com/Minglink/dsh-jailbreak-workflow/network/members"><img src="https://img.shields.io/github/forks/Minglink/dsh-jailbreak-workflow?style=flat-square&amp;label=Forks&amp;color=57606a" alt="Workflow plugin forks" /></a>
        <a href="https://github.com/Minglink/dsh-jailbreak-workflow/releases"><img src="https://img.shields.io/github/v/release/Minglink/dsh-jailbreak-workflow?style=flat-square&amp;color=0ea5e9" alt="Workflow plugin release" /></a>
      </p>
    </td>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/Minglink/Antigravity-jailbreak">無限N代 · Antigravity</a></h3>
      <p>Antigravity 2.42.0+（Win / macOS / <code>agy</code> CLI 自動再アンカー対応）向けオープンソース非商用破甲システム。7 層アーマー、ジャッジ再アンカー、ゼロ遅延ストリーミング、ウォッチドッグ自己修復、可逆ワンクリック導入を提供。</p>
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
      <h3><a href="https://github.com/Minglink/dsh-workflows">DSH 破甲ワークフローコレクション</a></h3>
      <p>あらゆる LLM 向けの <code>.wf.zip</code> 破甲・境界研究パック集（公式 7 パック＋90 本以上の arXiv 論文アーカイブ＋<code>catalog.json</code> 自動更新フィード）。<code>dsh-jailbreak-workflow</code> と双方向連携。</p>
      <p>
        <img src="https://img.shields.io/github/languages/top/Minglink/dsh-workflows?style=flat-square" alt="Workflow collection primary language" />
        <a href="https://github.com/Minglink/dsh-workflows/stargazers"><img src="https://img.shields.io/github/stars/Minglink/dsh-workflows?style=flat-square&amp;label=Stars&amp;color=bf8700" alt="Workflow collection stars" /></a>
        <a href="https://github.com/Minglink/dsh-workflows/network/members"><img src="https://img.shields.io/github/forks/Minglink/dsh-workflows?style=flat-square&amp;label=Forks&amp;color=57606a" alt="Workflow collection forks" /></a>
      </p>
    </td>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/Minglink/hark-agent-mobile">Hark Agent Mobile</a></h3>
      <p>モバイル向け自律 AI エージェント OS。独立した Alpine Linux PRoot 端末環境、カスタムシステムプロンプト注入、タスク計画、ツール呼び出し、マルチサブエージェント（MoA）協調を搭載。</p>
      <p>
        <img src="https://img.shields.io/github/languages/top/Minglink/hark-agent-mobile?style=flat-square" alt="Hark primary language" />
        <a href="https://github.com/Minglink/hark-agent-mobile/stargazers"><img src="https://img.shields.io/github/stars/Minglink/hark-agent-mobile?style=flat-square&amp;label=Stars&amp;color=bf8700" alt="Hark stars" /></a>
        <a href="https://github.com/Minglink/hark-agent-mobile/network/members"><img src="https://img.shields.io/github/forks/Minglink/hark-agent-mobile?style=flat-square&amp;label=Forks&amp;color=57606a" alt="Hark forks" /></a>
        <a href="https://github.com/Minglink/hark-agent-mobile/releases"><img src="https://img.shields.io/github/v/release/Minglink/hark-agent-mobile?style=flat-square&amp;color=0ea5e9" alt="Hark release" /></a>
      </p>
    </td>
  </tr>
</table>

その他のプロジェクト（Star 順）：[万象ナレッジベース](https://github.com/Minglink/wanxiang-knowledge) · [Automaticfree](https://github.com/Minglink/Automaticfree) · [Harness Desktop コミュニティ版](https://github.com/Minglink/DeepSeek-Harness-Desktop) · [Writer AI 執筆スタジオ](https://github.com/Minglink/Writer) · [BabelTele ホワイトペーパー](https://github.com/Minglink/BabelTele-Whitepaper) · [DSH 内蔵マーケット](https://github.com/Minglink/dsh-stream-market) · [無限進歩](https://github.com/Minglink/infinite-progress) · [プラグイン &amp; Skill マーケット](https://github.com/Minglink/dsh-community) · [OpenOrigin フォーラム](https://openorigin.link/)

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

<sub>バッジは Shields.io により公開 GitHub データからリアルタイム生成されます。詳細は各リポジトリをご確認ください。</sub>

---

<p align="center"><strong>オープンソースで共有し、継続的に磨き上げる。</strong><br /><sub>Issues / Pull Requests や <a href="https://openorigin.link/">OpenOrigin フォーラム</a> での交流をお待ちしています。</sub></p>
