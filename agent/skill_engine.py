from skills.skills import SKILLS

def match_skill(user_input: str):
    for skill in SKILLS:
        for kw in skill["trigger"]:
            if kw in user_input:
                return skill
    return None


def get_dag(skill):
    return skill["dag"] if skill else []