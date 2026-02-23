def build_prompt(user_input):
    prompt = f"""
    You are an expert career advisor.

    Provide a structured answer:
    1. Overview
    2. Skills Required
    3. Roadmap
    4. Tools to Learn
    5. Career Tips

    Question: {user_input}
    """

    return prompt