from flask import Flask, request, jsonify
import anthropic

app = Flask(__name__)
client = anthropic.Anthropic(api_key="BURAYA_API_KEY")

SYSTEM_PROMPT = """Sen Steal a Brainrot oyununun kod çözücüsüsün..."""

@app.route('/ask', methods=['POST'])
def ask():
    data = request.json
    riddle = data.get('riddle', '')
    
    message = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=100,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": riddle}]
    )
    
    return jsonify({"answer": message.content[0].text})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
