def initialize_memory():
    return []

def update_memory(memory, user_input, ai_response):
    memory.append({
        "user": user_input,
        "ai": ai_response
    })
    return memory