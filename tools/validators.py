def validate(tool, args):
    rules = {
        "list_files": ["path"],
        "read_file": ["path"],
        "search_text": ["path", "keyword"],
    }

    if tool in rules:
        for k in rules[tool]:
            if k not in args:
                raise ValueError(f"missing arg: {k}")