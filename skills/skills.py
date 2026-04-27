SKILLS = [
    {
        "name": "code_analysis",
        "trigger": ["代码", "项目", "结构", "分析"],
        "dag": ["list_files", "read_file", "mcp.ai.summarize"]
    },
    {
        "name": "web_research",
        "trigger": ["搜索", "网页", "资料"],
        "dag": ["mcp.web.fetch", "mcp.ai.summarize"]
    },
    {
        "name": "debug_helper",
        "trigger": ["报错", "异常", "bug"],
        "dag": ["read_file", "search_text", "mcp.ai.summarize"]
    }
]