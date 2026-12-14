# WorkBuddy Setup Guide / WorkBuddy 接入指南

This repository provides first-class integration for **Tencent WorkBuddy** (`.workbuddy/` project config, global/project skill installation, one-click `.zip` skill pack export for WorkBuddy Desktop GUI, and Blender MCP connector config).

本仓库为 **腾讯 WorkBuddy** 提供原生接入口，支持项目级 `.workbuddy/` 配置、全局 `~/.workbuddy/skills/` 一键部署，以及 **WorkBuddy 桌面端 `.zip` 技能包直接导入**。

---

## Option 1: WorkBuddy Desktop GUI Zip Import (Easiest / 最简单：桌面端一键导入)

1. Generate a ready-to-import WorkBuddy skill archive:
   ```bash
   python tools/blender_skills_cli.py export-workbuddy-zip --output dist/blender-skills-workbuddy.zip
   ```
2. Open **WorkBuddy Desktop** → **Skills（技能管理）** → **添加技能 / 导入本地技能包**.
3. Select `dist/blender-skills-workbuddy.zip` (or import individual skill folders containing `SKILL.md`).
4. Type `/skills` in WorkBuddy chat (or restart WorkBuddy) and confirm **`blender-studio-router`** and your selected specialist skills appear as **已启用**.

---

## Option 2: CLI One-Command Install / 命令行一键安装

```bash
# Install globally into ~/.workbuddy/skills/ (macOS/Linux) or %USERPROFILE%\.workbuddy\skills\ (Windows)
python tools/blender_skills_cli.py install --host workbuddy --scope global

# Or install into a specific project's .workbuddy/ directory
python tools/blender_skills_cli.py install --host workbuddy --scope project --target /path/to/project
```

Add `--dry-run` to preview changes without copying files.

---

## Option 3: Project-Level `.workbuddy/` Directory / 项目级自动接入

Opening this repository directly in WorkBuddy provides:
- **`.workbuddy/skills/blender-studio-router/SKILL.md`** — Bilingual (中文/English) master router covering all 103 Blender skills & `scripts/blender/` automation tools.
- **`.workbuddy/mcp.json`** — Preconfigured `blender` MCP server connecting to BlenderMCP (`localhost:9876`).
- **`.workbuddy/settings.json`** — Declares `.workbuddy/skills`, `skills-extra`, and `.claude/skills` skill directories.

---

## Connecting Blender MCP in WorkBuddy / 在 WorkBuddy 中配置 Blender MCP

1. Ensure [uv](https://docs.astral.sh/uv/getting-started/installation/) and the [BlenderMCP addon](https://github.com/ahujasid/blender-mcp) are installed, and click **Connect** in Blender's `N` sidebar (`localhost:9876`).
2. Copy `.workbuddy/mcp.json` into your WorkBuddy global MCP config (`~/.workbuddy/mcp.json` or `%USERPROFILE%\.workbuddy\mcp.json`), or add a **Custom Connector** in WorkBuddy Settings with:
   - **Command**: `uvx` (or full path to `uvx.exe` on Windows)
   - **Args**: `--python 3.11 blender-mcp`
   - **Env**: `BLENDER_HOST=localhost`, `BLENDER_PORT=9876`, `DISABLE_TELEMETRY=true`

---

## Recommended First Prompts in WorkBuddy / 推荐测试指令

- *"调用 blender-studio-router，帮我规划一个 3D 打印机械按键帽模型，并检查壁厚和悬垂角度。"*
- *"使用 product-packshot-studio 搭建一个香水瓶电商棚拍场景，并渲染 360 度展示图。"*
- *"用 guofeng-ink-3d 风格搭建一座青绿山水悬崖凉亭，再按 web3d-threejs-babylon 标准导出轻量化 GLB。"*
