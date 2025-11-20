import google.generativeai as genai

# 1️⃣ API Key
genai.configure(api_key="AIzaSyAlNx7771-ggaq_VRiiOGxmZG0-k8hnuNo")  # <--actual API key

# 2️⃣ Generate motivational quote
response = genai.generate_text(
    model="text-bison-001",
    prompt="Give me a motivational quote"
)

# 3️⃣ Print the text
print(response.text)
