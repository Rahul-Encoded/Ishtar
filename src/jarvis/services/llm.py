import httpx

from jarvis.config import settings

SYSTEM_PROMPT = "You are ishtar, my helpful, concise AI Assistant"

async def generate_reply(message:str) -> str:
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": message}
    ] 

    async with httpx.AsyncClient(timeout = 60.0) as client:
        if settings.llm_provider == "ollama":
            url = f"{settings.ollama_base_url.rstrip('/')}/api/chat"
            payload = {
                "model": settings.ollama_model,
                "messages": messages,
                "stream": False, #Why false?
            }
            response = await client.post(url, json = payload) #Where did client come from?
            response.raise_for_status() #What is this
            return response.json()["message"]["content"]
        
        if settings.cloud_api_key is None:
            raise ValueError("CLOUD_API_KEY must be set when LLM_PROVIDER=cloud")

        url = f"{settings.cloud_base_url.rstrip('/')}/chat/completions" #Why are we using rstrip when we anyways gonna add / later? 
        headers = {
            "Authorization": f"Bearer {settings.cloud_api_key.get_secret_value()}",
        }
        payload = {
            "model": settings.cloud_model,
            "messages": messages,
        }
        response = await client.post(url, headers = headers, json = payload)
        response.raise_for_status()
        return response.json()["choices"][0]["message"]["content"]

