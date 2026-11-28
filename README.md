<div align="center">

# Hi, I'm c1t1zen 👋

**Full-stack dev & AI builder in Los Angeles.** I ship tools where AI, creative media and data visualization meet: games, research engines, music-hardware guides and the dev tooling that keeps them running.

[![Website](https://img.shields.io/badge/c1t1zen.com-000000?style=flat-square&logo=googlechrome&logoColor=white)](https://c1t1zen.com)
[![X](https://img.shields.io/badge/@c1t1zen-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/c1t1zen)
[![Instagram](https://img.shields.io/badge/@c1t1zen-E4405F?style=flat-square&logo=instagram&logoColor=white)](https://instagram.com/c1t1zen)
[![LinkedIn](https://img.shields.io/badge/in/c1t1zen-0A66C2?style=flat-square&logo=linkedin&logoColor=white)](https://linkedin.com/in/c1t1zen)
![Profile views](https://komarev.com/ghpvc/?username=c1t1zen1&color=0969da&style=flat-square&label=profile+views)

<img src="assets/stats.svg" alt="GitHub stats: public projects, stars, merged PRs, releases and top languages, regenerated daily by GitHub Actions" width="720">

</div>

## 🚀 What I'm shipping

| Project | What it is | Try it |
|---|---|---|
| 🐾 **[Michi-Neko: The Cat Philosopher's Path](https://github.com/c1t1zen1/Michi-Neko-The-Cat-Philosophers-Path)** | A meditative third-person cat exploration game in a stylized Kyoto valley. Three.js, procedural everything, a rooftop run, an in-browser CAD and audio studio. | [▶ Play in your browser](https://c1t1zen1.github.io/Michi-Neko-The-Cat-Philosophers-Path/) · [💬 Discussions](https://github.com/c1t1zen1/Michi-Neko-The-Cat-Philosophers-Path/discussions) |
| 🗞️ **[markgitup research desk](https://github.com/c1t1zen1/markgitup-research-desk)** | An autonomous hourly research desk: a local LLM picks an angle, gathers evidence with SearXNG and publishes a sourced article. | [Read the desk](https://c1t1zen1.github.io/markgitup-research-desk/) |
| 🎛️ **[MPC Sample Secrets](https://github.com/c1t1zen1/MPC-Sample-Secrets)** | The community guidebook for the Akai MPC Sample: interactive control map, 119-combo codex, MIDI config, a Web MIDI pad tester. | [Open the guide](https://c1t1zen1.github.io/MPC-Sample-Secrets/) |
| 🦀 **[RUSTUP](https://github.com/c1t1zen1/RUSTUP)** | A six-session Rust master class with labs, homework, an auto-grader and a robot TA. Opens fully configured in Codespaces. | [Course site](https://c1t1zen1.github.io/RUSTUP/) · [Open in Codespaces](https://codespaces.new/c1t1zen1/RUSTUP?quickstart=1) |
| 🖥️ **[RDP Launcher](https://github.com/c1t1zen1/RDP_Launcher)** | One-click RDP launcher. A tiny native Windows `.exe`, plus a macOS edition with a built-in Rust RDP client. | [Releases](https://github.com/c1t1zen1/RDP_Launcher/releases) |
| 📱 **[Ultimate Windows iPhone Manager](https://github.com/c1t1zen1/Ultimate_Windows_iPhone_Manager)** | Back up, clean up and explore your iPhone over USB. A zero-dependency, roughly 5 MB Windows app. | [Releases](https://github.com/c1t1zen1/Ultimate_Windows_iPhone_Manager/releases) |
| 🎞️ **[GIF IT](https://github.com/c1t1zen1/GIF_IT)** | Turn a folder of images into GIF or H.264/H.265 MP4. Desktop app, built for Windows and macOS on every push. | [Releases](https://github.com/c1t1zen1/GIF_IT/releases) |
| 🏭 **[page-factory](https://github.com/c1t1zen1/page-factory)** | Bring-your-own-model tool that turns a short brief into a complete self-contained HTML page. A template repo. | [Try it](https://c1t1zen1.github.io/page-factory/) |
| 🧪 **[GitHub Feature Lab](https://github.com/c1t1zen1/github-feature-lab)** | My hands-on tour of GitHub's platform: rulesets, auto-merge, environments, GHCR, release automation, LFS, security. Every claim links to the artifact that proves it. | [Lab site](https://c1t1zen1.github.io/github-feature-lab/) |

<details>
<summary>More projects</summary>

- 🦜 **[PARROT_REPORT](https://github.com/c1t1zen1/PARROT_REPORT)**: DALL·E illustrates the daily news as satirical art ([live](https://c1t1zen.com/PR/))
- 🗂️ **[One Hero, Three Bins](https://github.com/c1t1zen1/design-versioning-guide)**: a versioning system for Blender, renders and video ([guide](https://c1t1zen1.github.io/design-versioning-guide/))
- 🎚️ **[rpio](https://github.com/c1t1zen1/rpio)**: Raspberry Pi / Eurorack stereo DAC breakout
- 🎬 Colab notebooks for open video models: [Pyramid Flow](https://github.com/c1t1zen1/Pyramid-Flow-For-Colab) · [Ruyi](https://github.com/c1t1zen1/Ruyi-Models-For-Colab) · [SkyReels V1](https://github.com/c1t1zen1/SkyReels-V1-For-Colab) · [Zonos TTS](https://github.com/c1t1zen1/Zonos-For-Colab)
- 🔒 Private for now: NextGen AI Podcast, Security Checker, Mars Moms, a neural trading dashboard

</details>

## 🛠️ How I ship

Every public repo runs on the same pipeline. Shared community files and CI building blocks live in [`c1t1zen1/.github`](https://github.com/c1t1zen1/.github).

```mermaid
flowchart LR
    A[branch] --> B[pull request]
    B --> C{CI}
    C -->|tests · matrix builds · link checks| D[required check ✅]
    D --> E[auto-merge<br/>squash]
    E --> F[main]
    F --> G[tag v*]
    G --> H[release + notes + assets]
    G --> I[container → ghcr.io]
    F --> J[Pages deploy]
    K[Dependabot · CodeQL · secret scanning] -.-> B
```

- **CI everywhere:** matrix builds on Windows, macOS and Linux, test suites, inverted *must-fail* checks for teaching labs, and a [reusable static-site link checker](https://github.com/c1t1zen1/.github/blob/main/.github/workflows/static-site-check.yml)
- **Protected `main`:** repository rulesets with required checks, squash-only merges, resolved review threads and **auto-merge**
- **Security by default:** Dependabot alerts and version updates, CodeQL, secret scanning with push protection, private vulnerability reporting and dependency review
- **Releases on tag:** generated, categorized notes, attached assets and checksums, and a container image on GHCR
- **Open collaboration:** issue forms, sub-issues and dependencies, Projects boards, Discussions with category forms and polls, `CITATION.cff`, Codespaces dev containers
- This README updates itself: a scheduled Action regenerates the stats card above and the activity below from the GitHub API, with no third-party widgets

## 📈 Recent activity

<!-- ACTIVITY:START -->
**🏷️ Latest releases**

- [github-feature-lab v1.0.0](https://github.com/c1t1zen1/github-feature-lab/releases/tag/v1.0.0) · 2026-11-28
- [Michi-Neko-The-Cat-Philosophers-Path v0.1.0-alpha](https://github.com/c1t1zen1/Michi-Neko-The-Cat-Philosophers-Path/releases/tag/v0.1.0-alpha) · 2026-11-28
- [RDP_Launcher macos-v1.1.0](https://github.com/c1t1zen1/RDP_Launcher/releases/tag/macos-v1.1.0) · 2026-11-17
- [RDP_Launcher macos-v1.0.0](https://github.com/c1t1zen1/RDP_Launcher/releases/tag/macos-v1.0.0) · 2026-11-06
- [RDP_Launcher v1.1.0](https://github.com/c1t1zen1/RDP_Launcher/releases/tag/v1.1.0) · 2026-07-06

**🔀 Recently merged pull requests**

- [Security: Dependabot, dependency review, SBOM export](https://github.com/c1t1zen1/github-feature-lab/pull/24) in `github-feature-lab` · 2026-11-28
- [Markdown showcase: alerts, Mermaid, math, GeoJSON, STL, footnotes](https://github.com/c1t1zen1/github-feature-lab/pull/23) in `github-feature-lab` · 2026-11-28
- [Track binary assets with Git LFS](https://github.com/c1t1zen1/github-feature-lab/pull/22) in `github-feature-lab` · 2026-11-28
- [Build the container on tag push (GITHUB_TOKEN events don't chain workflows)](https://github.com/c1t1zen1/github-feature-lab/pull/21) in `github-feature-lab` · 2026-11-28
- [Publish the lab site as a container image to GHCR on every release](https://github.com/c1t1zen1/github-feature-lab/pull/20) in `github-feature-lab` · 2026-11-28
- [Release automation: tag → release with generated notes and assets](https://github.com/c1t1zen1/github-feature-lab/pull/19) in `github-feature-lab` · 2026-11-28
<!-- ACTIVITY:END -->

## 🧰 Tech I reach for

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black)
![Rust](https://img.shields.io/badge/Rust-000000?style=flat-square&logo=rust&logoColor=white)
![Three.js](https://img.shields.io/badge/Three.js-000000?style=flat-square&logo=threedotjs&logoColor=white)
![Node.js](https://img.shields.io/badge/Node.js-339933?style=flat-square&logo=nodedotjs&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white)
![Anthropic Claude](https://img.shields.io/badge/Anthropic_Claude-191919?style=flat-square&logo=anthropic&logoColor=white)
![OpenAI](https://img.shields.io/badge/OpenAI-412991?style=flat-square&logo=openai&logoColor=white)
![Google Gemini](https://img.shields.io/badge/Google_Gemini-8E75B2?style=flat-square&logo=googlegemini&logoColor=white)
![ffmpeg](https://img.shields.io/badge/ffmpeg-007808?style=flat-square&logo=ffmpeg&logoColor=white)
![Blender](https://img.shields.io/badge/Blender-E87D0D?style=flat-square&logo=blender&logoColor=white)
