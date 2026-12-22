
from .. import config



def chat(message: list[dict], tools: list | None,
         temperature: float | None) -> dict:
    """Send message to the model. Returns a plain dict:
    {
        "contant": str,
        "tool_call": [{"name": str, "arguments": dict, ...}],
        "stats": {"seconds": float, "prompt_tokens": int, "output_tokens": int}
    }
    """
    ...

