from google import genai

client = genai.Client(api_key="AIzaSyB_BVLYQvkb8hXrI3kz2O5sl2xJRgRfm_U")
question=input("what is your question")

response = client.models.generate_content(
    model="gemini-3-flash-preview", contents="Explain how AI works in a few words"
)
print(response.text) 