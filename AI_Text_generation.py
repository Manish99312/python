from google import genai

client = genai.Client(api_key="YOUR_API_KEY_HERE")

prompt = input("Enter your prompt: ")

response = client.interactions.create(
    model="gemini-3.6-flash",
    input=prompt
)

print("\nThe response is:")
print(".............")
print(response.output_text)