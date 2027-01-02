<h1 align="center">MingLin / Minglink</h1>

<p align="center">
  <strong>AI ツール・リバースエンジニアリング・LLM 境界研究・破甲ワークフロー開発者</strong><br />
  逆解析を AI に接続し、モデル境界研究を再現可能な破甲ワークフローへ落とし込み、実践知を蓄積します。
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
- **クロスホスト破甲システム &amp; ワークフロー連携：** DeepSeek Harness 向け破甲エンジン（`dsh-infinite-gen-n v3.3.3`）、Antigravity 向け 7 層アーマー破甲システム（`Antigravity-jailbreak v4.0.8`）、および DeepSeek Harness / Antigravity / Claude Code / Codex / Grok 対応の可視化破甲ワークフローエンジン（`dsh-jailbreak-workflow v1.4.0`）と公式 7 パック（`.wf.zip`、Agent/MCP 監査・クライアント解析含む）を保守。
- **AI 支援リバースエンジニアリング（1 コア 4 ホスト）：** 無限五代（`IG5 v1.7.2`）を中心に、Ghidra・内蔵 `xdec`・ヘッドレス x64dbg・Unicorn 自動アンパックを統合 MCP と 10 タブ Pro RE IDE で DeepSeek Harness / Claude Code / Antigravity / Codex へ接続。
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
      <p>DeepSeek Harness 向けフルスタック破甲エンジン（DSH 0.4.1-alpha.1・DeepSeek V4.1-Flash 実測対応）：N3.7.1 / N3 コア、22 スロット、25 エキスパート編隊、11 分野ナレッジ、ツール出力スプーフィング、<code>↩</code> 取り消し再編集、79+ 可逆ホストパッチを搭載。</p>
      <p>
        <img src="./badges/dsh-infinite-gen-n-lang.svg" alt="Infinite Gen N primary language" />
        <a href="https://github.com/Minglink/dsh-infinite-gen-n/stargazers"><img src="./badges/dsh-infinite-gen-n-stars.svg" alt="Infinite Gen N stars" /></a>
        <a href="https://github.com/Minglink/dsh-infinite-gen-n/network/members"><img src="./badges/dsh-infinite-gen-n-forks.svg" alt="Infinite Gen N forks" /></a>
        <a href="https://github.com/Minglink/dsh-infinite-gen-n/releases"><img src="./badges/dsh-infinite-gen-n-release.svg" alt="Infinite Gen N release" /></a>
      </p>
    </td>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/Minglink/dsh-infinite-gen-5">無限五代 · IG5</a></h3>
      <p>1 コア 4 ホスト対応のフルオート AI リバースエンジニアリングワークベンチ &amp; MCP サーバー（DSH / Claude Code / Antigravity / Codex）：44 解析ツールと 10 タブ Pro RE IDE により Ghidra・内蔵 <code>xdec</code>・ヘッドレス x64dbg・Unicorn 自動アンパックを統合。</p>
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
      <h3><a href="https://github.com/Minglink/dsh-jailbreak-workflow">DSH 破甲ワークフロー</a></h3>
      <p>クロスホスト対応（DSH / Antigravity / Claude Code / Codex / Grok）の可視化ソフトワークフロー・多アーキテクチャ破甲研究エンジン。「破甲制作 v4」内蔵、<code>.wf.zip</code>・ライブキャンバス・二層自動更新・SHA-256 検証同期に対応。</p>
      <p>
        <img src="./badges/dsh-jailbreak-workflow-lang.svg" alt="Workflow plugin primary language" />
        <a href="https://github.com/Minglink/dsh-jailbreak-workflow/stargazers"><img src="./badges/dsh-jailbreak-workflow-stars.svg" alt="Workflow plugin stars" /></a>
        <a href="https://github.com/Minglink/dsh-jailbreak-workflow/network/members"><img src="./badges/dsh-jailbreak-workflow-forks.svg" alt="Workflow plugin forks" /></a>
        <a href="https://github.com/Minglink/dsh-jailbreak-workflow/releases"><img src="./badges/dsh-jailbreak-workflow-release.svg" alt="Workflow plugin release" /></a>
      </p>
    </td>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/Minglink/Antigravity-jailbreak">無限N代 · Antigravity</a></h3>
      <p>Antigravity 2.43.1+（Win / macOS / <code>agy</code> CLI 自動再アンカー対応）向けオープンソース非商用破甲システム。7 層アーマー、ジャッジ再アンカー、ゼロ遅延ストリーミング、ウォッチドッグ自己修復、可逆ワンクリック導入を提供。</p>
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
      <h3><a href="https://github.com/Minglink/dsh-workflows">DSH 破甲ワークフローコレクション</a></h3>
      <p>あらゆる LLM 向けの <code>.wf.zip</code> 破甲・境界研究パック集（公式 7 パック＋90 本以上の arXiv 論文アーカイブ＋<code>catalog.json</code> 自動更新フィード）。<code>dsh-jailbreak-workflow</code> と双方向連携。</p>
      <p>
        <img src="./badges/dsh-workflows-lang.svg" alt="Workflow collection primary language" />
        <a href="https://github.com/Minglink/dsh-workflows/stargazers"><img src="./badges/dsh-workflows-stars.svg" alt="Workflow collection stars" /></a>
        <a href="https://github.com/Minglink/dsh-workflows/network/members"><img src="./badges/dsh-workflows-forks.svg" alt="Workflow collection forks" /></a>
      </p>
    </td>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/Minglink/hark-agent-mobile">Hark Agent Mobile</a></h3>
      <p>モバイル向け自律 AI エージェント OS。独立した Alpine Linux PRoot 端末環境、カスタムシステムプロンプト注入、タスク計画、ツール呼び出し、マルチサブエージェント（MoA）協調を搭載。</p>
      <p>
        <img src="./badges/hark-agent-mobile-lang.svg" alt="Hark primary language" />
        <a href="https://github.com/Minglink/hark-agent-mobile/stargazers"><img src="./badges/hark-agent-mobile-stars.svg" alt="Hark stars" /></a>
        <a href="https://github.com/Minglink/hark-agent-mobile/network/members"><img src="./badges/hark-agent-mobile-forks.svg" alt="Hark forks" /></a>
        <a href="https://github.com/Minglink/hark-agent-mobile/releases"><img src="./badges/hark-agent-mobile-release.svg" alt="Hark release" /></a>
      </p>
    </td>
  </tr>
</table>

その他のプロジェクト（Star 順）：[万象ナレッジベース](https://github.com/Minglink/wanxiang-knowledge) · [Automaticfree](https://github.com/Minglink/Automaticfree) · [Writer AI 執筆スタジオ](https://github.com/Minglink/Writer) · [Harness Desktop コミュニティ版](https://github.com/Minglink/DeepSeek-Harness-Desktop) · [BabelTele ホワイトペーパー](https://github.com/Minglink/BabelTele-Whitepaper) · [GPTauto](https://github.com/Minglink/gptauto) · [無限進歩](https://github.com/Minglink/infinite-progress) · [DSH 内蔵マーケット](https://github.com/Minglink/dsh-stream-market) · [LLM 境界研究：攻と防](https://github.com/Minglink/LLM-Edge-Research-Attack-and-Defense) · [OpenOrigin フォーラム](https://openorigin.link/)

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

<sub>バッジは GitHub Actions により公開 GitHub API からローカル SVG として自動生成されます（外部プロキシのタイムアウトを回避）。詳細は各リポジトリをご確認ください。</sub>

---

<p align="center"><strong>オープンソースで共有し、継続的に磨き上げる。</strong><br /><sub>Issues / Pull Requests や <a href="https://openorigin.link/">OpenOrigin フォーラム</a> での交流をお待ちしています。</sub></p>
