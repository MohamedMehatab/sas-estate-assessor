# smoke_test.py — Week 0: confirms the key loads from .env and the API answers
from dotenv import load_dotenv
import anthropic

load_dotenv()                      # reads ANTHROPIC_API_KEY from .env
client = anthropic.Anthropic()     # picks up the key from the environment

msg = client.messages.create(
    model="claude-haiku-5-5",      # cheapest current model, fine for a ping
    max_tokens=50,
    messages=[{"role": "user", "content": "Reply with exactly: setup ok"}],
)
print(msg.content[0].text)
print("tokens in/out:", msg.usage.input_tokens, msg.usage.output_tokens)
