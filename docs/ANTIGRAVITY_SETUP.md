# Antigravity Setup Guide / Antigravity 接入指南

This repository natively supports **Google Antigravity** (Antigravity IDE & `agy` CLI) with **zero file duplication**, progressive skill disclosure across all **103 skills**, a bundled native plugin, and Blender MCP integration.

本仓库原生支持 **Antigravity** 定制体系，打开工作区即可零复制自动加载全部 **103 项专业 Blender 技能**、统一规则与 Blender MCP 连接配置。

---

## Option 1: Workspace Auto-Discovery (Recommended / 推荐：工作区自动发现)

Clone or open this repository directly in Antigravity:

```bash
git clone https://github.com/af2024128-lab/blender-skills.git
```

Antigravity automatically discovers:
1. **`.agents/skills.json`** — Registers all 95 upstream skills in `.claude/skills/` (excluding `references`) **plus** all 8 new innovation skills in `skills-extra/`.
2. **`.agents/plugins/blender-skills-pro/`** — Native Antigravity plugin containing:
   - `plugin.json` — Plugin manifest
   - `mcp_config.json` — Blender MCP server (`localhost:9876`)
   - `rules/AGENTS.md` — Consolidated director & innovation-skill routing rules
3. **`GEMINI.md` & `AGENTS.md`** — Project-level hierarchical workspace rules.

---

## Option 2: Install Globally or Into Another Project / 安装到全局或其他项目

Use the included zero-dependency installer CLI:

```bash
# Install into another project's .agents/ directory
python tools/blender_skills_cli.py install --host antigravity --scope project --target /path/to/your/project

# Install globally into ~/.gemini/config/ (available across all Antigravity workspaces)
python tools/blender_skills_cli.py install --host antigravity --scope global
```

Use `--dry-run` first to preview every file that will be installed.

---

## Blender MCP Configuration Notes (Windows vs macOS/Linux)

The plugin ships `.agents/plugins/blender-skills-pro/mcp_config.json`:

```json
{
  "mcpServers": {
    "blender": {
      "command": "uvx",
      "args": ["--python", "3.11", "blender-mcp"],
      "env": {
        "BLENDER_HOST": "localhost",
        "BLENDER_PORT": "9876",
        "UV_PYTHON_PREFERENCE": "only-managed",
        "DISABLE_TELEMETRY": "true"
      }
    }
  }
}
```

- **Windows tip**: If `uvx` is not resolved inside Antigravity's GUI environment, replace `"command": "uvx"` with the absolute path printed by `where.exe uvx` (e.g., `C:\\Users\\YOUR_USER\\.local\\bin\\uvx.exe`), or use `"command": "cmd"` with `"args": ["/c", "uvx", "--python", "3.11", "blender-mcp"]`.
- **Inspect active MCP servers**: In Antigravity, open **Additional Options (...) → MCP Servers** and verify `blender` is connected after clicking **Connect to Claude** inside Blender's **BlenderMCP** sidebar (`N`).

---

## Verify Setup / 验证是否接入成功

1. Run repository validation:
   ```bash
   python tools/blender_skills_cli.py validate
   ```
2. Test bilingual skill routing:
   ```bash
   python tools/blender_skills_cli.py route "做一个新中式青绿山水凉亭并导出 Three.js 网页模型"
   ```
3. In Antigravity chat, try:
   - *"Inspect the active Blender scene and run a QA audit for Web3D export."*
   - *"使用 guofeng-ink-3d 和 product-packshot-studio 思路设计一个青瓷茶盏展示场景"*
