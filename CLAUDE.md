# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## 项目概述

一个基于 Python 的 AI Agent 框架，使用 Ollama 作为本地 LLM 后端，通过 MCP (Model Context Protocol) 架构连接多个工具服务器。Agent 根据用户输入匹配 Skill，生成工具执行计划，按 DAG 顺序执行工具并聚合结果。

## 运行方式

```bash
# 安装依赖（目前 requirements.txt 为空，需手动安装）
pip install requests fastapi uvicorn

# 启动主 Agent（需在 Ollama 运行后）
python agent/main.py "分析当前项目结构"

# 启动 MCP 服务器（三个独立进程）
uvicorn mcp_servers.file_server:app --port 8001
uvicorn mcp_servers.ai_server:app --port 8002
uvicorn mcp_servers.web_server:app --port 8003
```

**前提条件：** Ollama 需在 `localhost:11434` 运行，默认模型为 `gemma4:26b`（可在 `config.py` 修改）。

## 架构总览

```
agent/          — 核心 Agent 引擎
  main.py       — 入口：Skill匹配 → 规划 → 工具执行 → 结果合成
  llm.py        — Ollama API 调用封装
  planner.py    — LLM 驱动的任务规划器，输出工具执行列表
  router.py     — 工具路由器，分发到本地工具或 MCP 远程工具
  memory.py     — 短期/长期记忆管理（窗口大小10）
  skill_engine.py — Skill 关键词匹配 + DAG 提取
  memory.py     — 记忆系统

mcp/            — MCP 客户端
  client.py     — 调用远程 MCP 服务器的 HTTP 客户端

mcp_servers/    — MCP 工具服务器（FastAPI）
  file_server.py — 文件列表服务
  ai_server.py   — AI 摘要服务
  web_server.py  — 网页内容抓取服务

skills/         — Skill 定义
  skills.py     — Skill 列表：code_analysis / web_research / debug_helper

tools/          — 本地工具
  local_tools.py — list_files / read_file / search_text
  validators.py  — 工具参数校验
```

## 关键设计模式

1. **Skill 匹配机制**：`skills/skills.py` 定义 Skill 名称、触发关键词和对应的工具 DAG。`agent/skill_engine.py` 做简单关键词匹配。

2. **规划-执行循环**：`planner.py` 将用户输入 + Skill + 历史记忆发送给 LLM，LLM 返回工具名列表。`main.py` 按序执行每个工具，通过 `ToolRouter` 分发。

3. **Context 全局状态**：`main.py` 顶部定义全局 `context` dict，工具执行结果写入 context，供后续工具读取（如 `list_files` 结果供 `read_file` 选择文件）。

4. **Memory 窗口**：`Memory` 类维护短期列表（最多10条），溢出时归档到长期记忆。规划时注入最近 N 条短期记忆。

5. **最终合成**：所有工具执行完毕后，调用一次 LLM 做结果总结，避免中间过程产生冗余输出。

## 扩展指南

- **新增本地工具**：在 `tools/local_tools.py` 添加函数 → `tools/validators.py` 添加参数校验规则 → `agent/router.py` 添加路由分支。
- **新增 MCP 工具**：在 `mcp_servers/` 添加 FastAPI 服务 → `mcp/client.py` 添加调用逻辑 → `config.py` 注册服务器地址。
- **新增 Skill**：在 `skills/skills.py` 添加 {name, trigger[], dag[]} 条目。
