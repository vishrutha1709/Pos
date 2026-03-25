import os
import requests
from db import supabase

class ChatbotService:
    def __init__(self, api_key):
        self.api_key = api_key
        self.api_url = "https://api.openai.com/v1/chat/completions" # Or any generic LLM API

    def get_system_context(self):
        # Fetch high-level context from Database to send to LLM
        context_str = "You are a helpful Retail Store AI Assistant.\nSystem Data Summary:\n"
        if not supabase:
            return context_str + "Database not connected."
            
        try:
            prod_cnt = len(supabase.table('products').select('id').execute().data)
            low_inv = len(supabase.table('inventory').select('id').lte('stock_level', 10).execute().data)
            context_str += f"- Total Products: {prod_cnt}\n"
            context_str += f"- Products Low on Stock: {low_inv}\n"
            context_str += "Help the user navigate the system. The POS is at /sales/pos. Inventory is at /inventory."
        except Exception:
            context_str += "Could not load real-time db metrics."
            
        return context_str

    def get_response(self, user_message):
        if not self.api_key:
             return "AI Chatbot API Key is missing in .env configuration. Please configure OPENAI_API_KEY."

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        
        payload = {
            "model": "gpt-3.5-turbo",
            "messages": [
                {"role": "system", "content": self.get_system_context()},
                {"role": "user", "content": user_message}
            ],
            "max_tokens": 150
        }

        try:
            res = requests.post(self.api_url, json=payload, headers=headers, timeout=10)
            if res.status_code == 200:
                data = res.json()
                return data['choices'][0]['message']['content'].strip()
            else:
                return "Sorry, I am having trouble connecting to my brain right now."
        except Exception as e:
            return f"Error computing response: {str(e)}"
