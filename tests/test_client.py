from basellm._sync.client import SyncLLM
from basellm.types.results import GenerateTextResult
from basellm.types.messages import ModelMessage
from basellm.types.enums import Role

def test_client():
    client: SyncLLM = SyncLLM(
        openai_key="<OPENAI_API_KEY>",
        anthropic_key="<ANTHROPIC_API_KEY>",
        fireworks_key="<FIREWORKS_API_KEY>"
    )
    result: GenerateTextResult = client.generate_text(model_name="gpt-oss-120b", messages=[ModelMessage(role=Role.USER, content="Hello, how are you?")])
    print(result)
    assert 0 == 1