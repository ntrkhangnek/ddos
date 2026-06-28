import anthropic
import sys

API_KEY = "sk-ant-..."  # paste key của bạn

client = anthropic.Anthropic(api_key=API_KEY)

# Check status key
print("Đang kiểm tra API key...")

try:
    client.messages.create(
        model="claude-3-opus-20240229",
        max_tokens=10,
        messages=[{"role": "user", "content": "test"}]
    )
    print("✅ API key hoạt động! Bắt đầu chat.\n")
except Exception as e:
    print(f"❌ API key lỗi: {e}")
    sys.exit(1)

# Chat loop
messages = []

while True:
    user_input = input("Bạn: ")
    if user_input.lower() in ["exit", "quit", "q"]:
        print("Tạm biệt!")
        break
    
    messages.append({"role": "user", "content": user_input})
    
    response = client.messages.create(
        model="claude-3-opus-20240229",
        max_tokens=2000,
        messages=messages
    )
    
    reply = response.content[0].text
    messages.append({"role": "assistant", "content": reply})
    
    print(f"Claude: {reply}\n")
