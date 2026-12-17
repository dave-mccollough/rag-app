from tools import(
    get_current_time,
    roll_dice,
    generate_password,
    read_text_file
)

def execute_tool(user_input):
    text = user_input.lower()

    if "time" in text or "clock" in text:
        return f"\nCurrent Time: {get_current_time()}"

    if "dice" in text or "die" in text:
        return f"\nRolling Dice: {roll_dice()}"

    if "password" in text or "passcode" in text:
        return f"\nGenerated Password: {generate_password()}"

    if "summarize" in text:
        filename = user_input[10:].strip()
        file_content = read_text_file("data/" + filename)
        prompt = f"""
        Summarize the following document. 
        Document: {file_content}
        """
        return prompt

    if "explain" in text:
        filename = user_input[8:].strip()
        file_content = read_text_file("data/" + filename)
        prompt = f"""
        Explain the following document. 
        Document: {file_content}
        """
        return prompt

    if "ask" in text:
        parts = user_input.split(maxsplit=2)
        if len(parts) < 3:
            return "Please provide a filename and a question after the 'ask' command."
        filename = parts[1].strip()
        user_question = parts[2].strip()
        print(f"Filename: {filename}")
        print(f"User Question: {user_question}")
        file_content = read_text_file("data/" + filename)
        prompt = f"""
        You are given a document.

        Answer the user's question based on the document. If the answer is not present in the document, respond with "That information is not available."
        Document: {file_content}
        Question: {user_question}
        """
        return prompt

    return None
