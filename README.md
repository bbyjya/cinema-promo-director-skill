# Cinema Promo Director Skill (`cinema-promo-director`)

> **Google Flow (Veo 3.1) × OpenFilm × Multi-Act Studio Music** — End-to-End Agent Skill for Directing Movie-Grade Tech & Innovation Promo Films (Zero PPT Feel).

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](./LICENSE)
[![Agent Skill](https://img.shields.io/badge/Agent%20Skill-SKILL.md%20Standard-00d4ff.svg)](./skills/cinema-promo-director/SKILL.md)
[![Engine](https://img.shields.io/badge/Compositor-OpenFilm-ffc837.svg)](https://github.com/openfilm/openfilm)

将一份技术方案、论文或汇报 PPT，端到端导演并剪辑为 **60–90 秒 1080p 30fps 电影级实拍质感宣传片** 的完整 AI Agent Skill 工作流。彻底告别「动画 PPT 感」，融合 **Google Flow（Veo 3.1 1080p 写实镜头）**、**四幕差异化真曲混剪 + 定制音效** 与 **OpenFilm 六轨确定性非线性剪辑**。

---

## 核心特色 / Highlights

- **零 PPT 铁律（Zero-PPT Cinema Standard）**：拒绝静态截图、静态架构图、项目符号列表与证件照卡片；用写实科研指挥室、实操硬件特写、低空/工业航拍追踪与实时动态数据曲线讲清硬核技术。
- **Google Flow × Veo 3.1 写实摄影控场**：内置反卡通闪电、反过曝泛白、省积分（单次输出 `1` 条 + `0` 积分 1080p 升频）的 Prompt 工程手册与 4 点位抽帧质检工具。
- **四幕分曲真曲配乐 + 电影转场音效**：按「暗黑悬疑 → 赛博高燃 Drop → 精准科技电音 → 史诗交响高潮」四幕自动筛选并听审免版权工作室真曲，双音乐总线无缝交叉淡化，叠加按 JSON 切点合成的 48 kHz 立体声 Risers / Booms / Whooshes，并由 OpenFilm 自动母带定标至 `-14 LUFS`。
- **OpenFilm 六轨确定性渲染与强制复核**：统一 `2.35:1` 宽银幕影院遮幅、原生胶片颗粒与暗角（`--of-grain` / `--of-vignette`）、自动中文字体子集化（~140 KB 秒级加载）、`openfilm film look` 联系表预检 + 成片声画逐帧验收。

---

## 工作流全景 / Pipeline Architecture

```mermaid
flowchart LR
    A["1. 源文档拆解<br/>PPT / 论文 / 剧本"] --> B["2. 四幕电影分镜<br/>痛点→实景→内核→闭环终章"]
    B --> C["3. Google Flow<br/>生成 1080p Veo 实拍镜头"]
    B --> D["4. 免版权真曲库<br/>四幕选曲+听审卡点+SFX"]
    C --> E["5. 抽帧质检淘汰<br/>contact_sheet.py 严审"]
    D --> F["6. OpenFilm 六轨剪辑<br/>字体子集 + film look 预检"]
    E --> F
    F --> G["7. 1080p 30fps 渲染<br/>-14 LUFS 母带 + 全片复核"]
```

---

## 目录结构 / Repository Structure

```text
cinema-promo-director-skill/
├── README.md
├── LICENSE
├── .gitignore
└── skills/
    └── cinema-promo-director/
        ├── SKILL.md                           # 主工作流 Skill 指令（Agent 自动发现与按需加载）
        ├── references/
        │   ├── veo_prompt_craft.md            # Google Flow (Veo 3.1) 写实摄影 Prompt 手册与避坑指南
        │   ├── multi_act_audio_scoring.md     # 四幕分曲选曲、听审卡点与 -14 LUFS 混音指南
        │   └── openfilm_architecture.md       # OpenFilm 六轨工程、确定性协议与跨平台实操规范
        ├── scripts/
        │   ├── inspect_clips_contact_sheet.py # 批量 MP4 ffprobe + 4 时间点质检联系表生成器
        │   ├── fetch_mixkit_bgm.py            # 按四幕情绪抓取免版权 Mixkit 候选真曲工具
        │   ├── synth_cinema_sfx.py            # 按 JSON 切点清单合成 48 kHz 立体声电影音效轨
        │   └── subset_cjk_fonts.py            # 自动扫描 HTML 并子集化中文字体 + 全资产核验
        └── resources/
            ├── film_template.html             # OpenFilm 六轨 2.35:1 电影主时间线模板
            ├── cinema_scope.html              # 2.35:1 IMAX 宽银幕影院遮幅层
            ├── overlay_template.html          # 双阶段透明电影字幕叠层模板
            ├── finale_lockup_template.html    # 深蓝夜空高对比定格落版模板（零泛白）
            └── sfx_cues_example.json          # 示例四幕音效切点清单
```

---

## 快速安装与使用 / Quick Start

### 1. 作为 Agent Skill 安装到你的项目或全局目录
将 `skills/cinema-promo-director/` 复制到以下任意发现目录即可自动生效：
- **项目级（Antigravity / 通用 Agent）**：`<your-workspace>/.agents/skills/cinema-promo-director/`
- **Claude Code / Cursor / Codex**：`~/.claude/skills/cinema-promo-director/` 或项目 `.cursor/skills/`

### 2. 环境依赖
- **Node.js 20+**（通过 `npx openfilm` 运行 OpenFilm CLI）
- **FFmpeg & FFprobe**（加入系统 `PATH`，或通过 `--ffmpeg` / `--ffprobe` 传参）
- **Python 3.10+** 及基础依赖：
  ```bash
  pip install numpy pillow fonttools
  ```
- **Google Flow 账号**（[flow.google](https://flow.google)，用于浏览器联动生成 Veo 3.1 1080p 写实素材；如无 Flow 账号，也支持替换为本地实拍 MP4 或免版权 4K 航拍素材）

### 3. 触发示例
安装后直接向你的 AI Agent 下达类似指令即可激活整套电影级工作流：
> 「基于我的申报书 / PPT，用 `cinema-promo-director` 工作流联动 Google Flow 和 OpenFilm 制作一条 75 秒电影级宣传片，四幕采用不同风格配乐，杜绝 PPT 感。」

---

## 推送到你的 GitHub（`bbyjya`）指引

待你准备好上传到 GitHub 时，在 [bbyjya](https://github.com/bbyjya) 新建一个空仓库（例如 `cinema-promo-director-skill`），然后在本目录执行：

```bash
git init
git add .
git commit -m "feat: initial release of cinema-promo-director agent skill"
git branch -M main
git remote add origin https://github.com/bbyjya/cinema-promo-director-skill.git
git push -u origin main
```

## License

MIT © 2026 [bbyjya](https://github.com/bbyjya)
