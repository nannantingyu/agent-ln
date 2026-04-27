# agent/planner.py

from agent.llm import call_llm
import json

def planner(user_input, skill, memory=None):

    prompt = f"""
你是一个任务规划器（Agent Planner）。

用户输入：
{user_input}

当前 Skill：
{json.dumps(skill, ensure_ascii=False) if skill else "None"}

历史记忆（非常重要，用于推理）：
{json.dumps(memory, ensure_ascii=False) if memory else []}

请输出一个 tool 执行列表（JSON数组），例如：
["list_files", "read_file", "mcp.ai.summarize"]
"""

    return call_llm(prompt)