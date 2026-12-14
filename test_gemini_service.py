from services.gemini_service import generate_answer

answer = generate_answer("What is an API? Explain in two sentences.")

print("Gemini Answer:")
print(answer)