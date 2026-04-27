import json
import os
from agent.planner import planner
from agent.skill_engine import match_skill
from agent.router import ToolRouter
from agent.memory import Memory
from agent.llm import call_llm

context = {
    "base_path": "."
}

def run_agent(user_input):

    memory = Memory()
    router = ToolRouter()

    # 1. skill match
    skill = match_skill(user_input)
    print("🎯 Skill:", skill["name"] if skill else None)

    # 2. memory injection into planner
    recent_memory = memory.get_recent()

    plan = planner(user_input, skill, recent_memory)
    plan = json.loads(plan)

    print("📌 Plan:", plan)

    results = []

    # 3. execute loop
    for tool in plan:
        print("\n⚙️ Tool:", tool)

        args = {}

        if tool == "list_files":
            args = {"path": "."}

        elif tool == "read_file":
            # 从 list_files 结果选一个文件
            files = context.get("files", [])
            for f in files:
                full_path = os.path.join(".", f)
                if os.path.isfile(full_path):
                    args = {"path": full_path}
                    break

        elif tool == "mcp.ai.summarize":
            args = {"text": str(context.get("content", ""))}

        # execute tool
        result = router.execute(tool, args)

        print("👀 Result:", result)

        # =========================
        # context update
        # =========================
        context["last"] = result

        if tool == "list_files":
            context["files"] = result["files"]

        if tool == "read_file":
            context["content"] = result

        # =========================
        # MEMORY WRITE（关键新增）
        # =========================
        memory.add({
            "tool": tool,
            "args": args,
            "result": str(result)
        })

        results.append(result)

    # 4. final synthesis（只做一次！！！）
    final = call_llm(f"""
你是一个 Agent Result Synthesizer。

请根据以下信息完成最终回答：

=====================
用户输入
=====================
{user_input}

=====================
Skill
=====================
{skill}

=====================
执行过程（工具链）
=====================
{json.dumps(memory.get_recent(), ensure_ascii=False)}

=====================
执行结果
=====================
{json.dumps(results, ensure_ascii=False)}

=====================
要求
=====================
1. 不要猜测用户意图
2. 只基于执行结果总结
3. 输出清晰的项目分析结论
4. 如果是代码项目，按结构解释模块

输出最终结果：
""")

    print("\n✅ FINAL:", final)
    return final


if __name__ == "__main__":
    import sys
    user_input = sys.argv[1] if len(sys.argv) > 1 else "分析当前项目结构"
    run_agent(user_input)