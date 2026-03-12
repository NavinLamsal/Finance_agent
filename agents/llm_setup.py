from langchain_openai import ChatOpenAI
import httpx

def get_local_llm():
    """
    Connects to the LM Studio local server with connection pooling for concurrent requests.
    """
    # Create a custom httpx client with connection pooling
    http_client = httpx.Client(
        limits=httpx.Limits(max_connections=10, max_keepalive_connections=5),
        timeout=httpx.Timeout(60.0)
    )

    # LM Studio acts as a local OpenAI server
    return ChatOpenAI(
        base_url="http://localhost:1234/v1", 
        api_key="not-needed",
        model_name="typhoon2-qwen2.5-7b-instruct", 
        temperature=0.6,
        streaming=True,
        http_client=http_client
    )
