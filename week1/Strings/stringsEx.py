name = "   Alice   "
clean_name = name.strip()  # Removes leading/trailing spaces -> "Alice"
role = "AI Engineer"

# f-string formatting
greeting = f"Hello, {clean_name}! Role: {role.upper()}"
print(greeting)  # Output: Hello, Alice! Role: AI ENGINEER