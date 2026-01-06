import os
from dotenv import load_dotenv


load_dotenv()

AI_CONTEXTUALIZE_PROMPT = os.getenv('AI_CONTEXTUALIZE_PROMPT')
AI_SYSTEM_PROMPT = os.getenv('AI_SYSTEM_PROMPT')

EVOLUTION_API_URL = os.getenv('EVOLUTION_API_URL')
EVOLUTION_INSTANCE_NAME = os.getenv('EVOLUTION_INSTANCE_NAME')
EVOLUTION_AUTHENTICATION_API_KEY = os.getenv('AUTHENTICATION_API_KEY')

VECTOR_STORE_PATH = os.getenv('VECTOR_STORE_PATH')
RAG_FILES_DIR = os.getenv('RAG_FILES_DIR')
BUFFER_KEY_SUFFIX = os.getenv('BUFFER_KEY_SUFFIX')
DEBOUNCE_SECONDS = os.getenv('DEBOUNCE_SECONDS')
BUFFER_TTL = os.getenv('BUFFER_TTL')

# Ollama Configuration
OLLAMA_BASE_URL = os.getenv('OLLAMA_BASE_URL', 'http://localhost:11434')
OLLAMA_EMBEDDING_MODEL = os.getenv('OLLAMA_EMBEDDING_MODEL', 'nomic-embed-text')
OLLAMA_LLM_MODEL = os.getenv('OLLAMA_LLM_MODEL')

# Ajuste automático para execução dentro de contêiner Docker:
# se a URL apontar para localhost e o processo estiver em Docker,
# substitui por host.docker.internal para permitir que o container
# alcance o Ollama rodando no host.
try:
	if 'localhost' in OLLAMA_BASE_URL and os.path.exists('/.dockerenv'):
		OLLAMA_BASE_URL = OLLAMA_BASE_URL.replace('localhost', 'host.docker.internal')
except Exception:
	pass

REDIS_URL = os.getenv('CACHE_REDIS_URI')
