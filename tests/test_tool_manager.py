from tool_manager import execute_tool

print(execute_tool("What is the current time?"))
print(execute_tool("Roll a dice for me."))
print(execute_tool("Generate a random password."))
print(execute_tool("Tell me a joke."))  # This should return None since it's not a recognized tool command.