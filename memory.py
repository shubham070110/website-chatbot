def update_memory(memory, user_msg, bot_msg):
    memory.append(f"User: {user_msg}")
    memory.append(f"Bot: {bot_msg}")
    return memory[-6:]  # limit memory
