from services.llm_service import get_client

client = get_client()

for model in client.models.list():
    if "embedContent" in (model.supported_actions or []):
        print(model.name)