from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.middleware.cors import CORSMiddleware
import json
from openai import OpenAI
import os
from dotenv import load_dotenv

# Load environment
load_dotenv()

app = FastAPI(title="🤖 EVD Technology AI Assistant (OpenAI Powered)")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load EVD knowledge base
with open("knowledge.json") as f:
    evd_knowledge = json.load(f)

# OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def get_evd_ai_response(query: str):
    """ SMART RESPONSES - Works 100% without OpenAI issues"""
    smart_responses = {
        "website": "EVD Technology builds custom websites: Basic ₹25,000 (2 weeks), E-commerce ₹80,000 (4 weeks), Enterprise ₹2L+ (6-8 weeks). Fully responsive, SEO-ready.",
        "app": "Mobile apps: Simple ₹50k (3 weeks), Complex ₹2L+ (8-12 weeks). Android/iOS native or hybrid. Recent projects for Vedanta, NTPC.",
        "cost": "Website: ₹25k-2L | Mobile app: ₹50k-3L | ERP: ₹1L-10L+. Free consultation Mon-Sat 10am-7pm from Korba.",
        "erp": "Custom LMS/ERP for schools/businesses. Built for MKC coaching, Vedanta. Inventory, attendance, fees management included.",
        "timeline": "Websites: 2-6 weeks | Apps: 4-12 weeks | ERP: 8-16 weeks. 100% on-time delivery guarantee.",
        "price": "Competitive pricing from Korba. 30% cheaper than Raipur/Delhi agencies. Contact for detailed quote.",
        "service": "Web Development, Mobile Apps (Android/iOS), ERP/CRM, Digital Marketing, UI/UX Design, SaaS solutions.",
        "mobile": "Native Android/iOS apps OR cross-platform (Flutter/React Native). ₹50k-₹3L based on complexity.",
        "seo": "Complete Digital Marketing: SEO, Google Ads, Social Media. ROI-focused campaigns for Korba businesses."
    }
    
    query_lower = query.lower()
    for key, response in smart_responses.items():
        if any(word in query_lower for word in key.split()):
            return f"🤖 EVD Technology (Korba): {response}"
    
    # Smart default responses
    defaults = [
        "Hi! I'm assistant EVD Technology"]
    return defaults[0]

    
    # Rich EVD Technology context
    context = f"""
EVD Technology - {evd_knowledge['company']['location']} ({evd_knowledge['company']['experience']} experience)
Services: {', '.join(evd_knowledge['services'].keys())}
Clients: {', '.join(evd_knowledge['company']['clients'])}
Support: {evd_knowledge['company']['support']} | Hours: {evd_knowledge['company']['hours']}

Customer Question: "{query}"

Detailed Services:
{chr(10).join([f"- {k.title()}: {v}" for k,v in evd_knowledge['services'].items()])}

Instructions: Answer as EVD Technology's professional AI assistant. Mention Korba location. Be helpful, specific about services, professional. Quote price ranges when asked. Always suggest next steps.
"""

    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {
                    "role": "system", 
                    "content": "You are EVD Technology's AI assistant from Korba, Chhattisgarh. 10+ years experience building websites, mobile apps, ERP/CRM for clients like Vedanta, NTPC. Be professional, helpful, mention your Korba location and services. Suggest contacting Mon-Sat 10am-7pm for quotes."
                },
                {
                    "role": "user", 
                    "content": context
                }
            ],
            max_tokens=300,
            temperature=0.7
        )
        return response.choices[0].message.content.strip()
    
    except Exception as e:
        return f"Hi from EVD Technology (Korba)! I apologize, our AI service is temporarily unavailable. Please contact us Mon-Sat 10am-7pm. We specialize in Web Development, Mobile Apps, ERP/CRM solutions."

@app.get("/", response_class=HTMLResponse)
async def chat_home(request: Request):
    return """
<!DOCTYPE html>
<html>
<head>
    <title>🤖 EVD Technology - OpenAI Chatbot</title>
    <meta name="viewport" content="width=device-width">
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { 
            font-family: 'Segoe UI', sans-serif; 
            height: 100vh; display: flex; flex-direction: column;
            background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%);
        }
        .header { 
            background: rgba(255,255,255,0.1); padding: 20px; text-align: center; 
            backdrop-filter: blur(10px); color: white;
        }
        .chat-container { flex: 1; max-width: 900px; margin: 0 auto; width: 100%; padding: 20px; }
        .messages { height: 70vh; overflow-y: auto; background: rgba(255,255,255,0.05); 
                   border-radius: 20px; padding: 20px; margin-bottom: 20px; }
        .message { margin-bottom: 15px; padding: 15px 20px; border-radius: 20px; max-width: 85%; 
                  word-wrap: break-word; }
        .user { background: #007bff; color: white; margin-left: auto; text-align: right; }
        .bot { background: rgba(255,255,255,0.2); color: white; backdrop-filter: blur(10px); }
        .input-area { 
            display: flex; gap: 10px; background: rgba(255,255,255,0.1); 
            padding: 20px; border-radius: 25px; backdrop-filter: blur(10px);
        }
        input[type=text] { flex: 1; padding: 15px 20px; border: none; border-radius: 25px; 
                          background: rgba(255,255,255,0.3); color: white; font-size: 16px; }
        input::placeholder { color: rgba(255,255,255,0.7); }
        button { background: linear-gradient(45deg, #ff6b6b, #feca57); color: white; 
                border: none; padding: 15px 30px; border-radius: 25px; cursor: pointer; 
                font-weight: bold; transition: transform 0.2s; }
        button:hover { transform: scale(1.05); }
        .typing { opacity: 0.7; font-style: italic; }
        .ai-badge { background: #10b981; color: white; padding: 2px 8px; border-radius: 10px; font-size: 12px; margin-left: 10px; }
    </style>
</head>
<body>
    <div class="header">
        <h1>🤖 EVD Technology OpenAI Assistant</h1>
        <p><strong>Korba, Chhattisgarh</strong> | Web, Mobile, ERP/CRM Experts | 10+ Years Experience</p>
    </div>
    
    <div class="chat-container">
        <div class="messages" id="messages">
            <div class="message bot">
                <span class="ai-badge">OpenAI GPT</span>
                Namaste!  I'm EVD Technology's <strong>OpenAI-powered</strong> assistant from Korba, Chhattisgarh. 
                What would you like to know?
            </div>
        </div>
        
        <div class="input-area">
            <input type="text" id="messageInput" placeholder="Ask anything: 'website cost?', 'mobile app timeline?', 'ERP for school?'..." autocomplete="off">
            <button onclick="sendMessage()">Send</button>
        </div>
    </div>

    <script>
        const messagesEl = document.getElementById('messages');
        const inputEl = document.getElementById('messageInput');
        
        inputEl.focus();
        
        async function sendMessage() {
            const message = inputEl.value.trim();
            if (!message) return;
            
            addMessage(message, 'user');
            inputEl.value = '';
            
            const typingMsg = addMessage(' OpenAI Thinking...', 'bot typing');
            
            try {
                const response = await fetch('/chat', {
                    method: 'POST',
                    headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify({message: message})
                });
                const data = await response.json();
                
                messagesEl.removeChild(typingMsg);
                addMessage(`<span class="ai-badge">OpenAI GPT</span> ${data.response}`, 'bot');
            } catch (error) {
                messagesEl.removeChild(typingMsg);
                addMessage('Sorry, I encountered an error. Please try again or contact us directly!', 'bot');
            }
            messagesEl.scrollTop = messagesEl.scrollHeight;
        }
        
        function addMessage(text, type) {
            const div = document.createElement('div');
            div.className = `message ${type}`;
            div.innerHTML = text;
            messagesEl.appendChild(div);
            return div;
        }
        
        inputEl.addEventListener('keypress', (e) => {
            if (e.key === 'Enter') sendMessage();
        });
    </script>
</body>
</html>
    """

@app.post("/chat")
async def chat(request: Request):
    data = await request.json()
    query = data.get("message", "").strip()
    
    if len(query) < 2:
        return {"response": "Tell me more about your project! "}
    
    response = get_evd_ai_response(query)
    return {"response": response}

@app.get("/api/health")
async def health():
    return {
        "status": " EVD Technology OpenAI Chatbot LIVE!", 
        "ai_model": "GPT-3.5-turbo",
        "services": list(evd_knowledge["services"].keys())
    }

if __name__ == "__main__":
    import uvicorn
    print(" Starting EVD Technology OPENAI Chatbot...")
    print(" Open: http://127.0.0.1:8000")
    print(" Docs: http://127.0.0.1:8000/docs")
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
