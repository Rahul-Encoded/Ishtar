from typing import Literal #What is this?

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    llm_provider: Literal["ollama", "cloud"] = "ollama"
    ollama_base_url: str = "http://localhost:11434" # Ollama port 
    ollama_model: str = "hf.co/igorls/gemma-4-E4B-it-heretic-GGUF:Q5_K_M"
    cloud_base_url: str = "https://generativelanguage.googleapis.com/v1beta/openai"
    cloud_api_key: SecretStr | None = None #what is this |
    cloud_model: str = "gemini-4-hydrogen"

    model_config = SettingsConfigDict(
        env_file = ".env",
        env_file_encoding = "utf-8" #What is this utf-8?
    )

settings = Settings()
    
    