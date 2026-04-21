from app.llm.base_llm_client import BaseLLMClient
class OpenAIClient(BaseLLMClient):
    def __init__(self, api_key: str):
        import openai
        openai.api_key = api_key  # Set API key globally for the SDK
        self.openai = openai

    def generate(self, prompt: str) -> str:
        """
        Generate LLM completion using OpenAI ChatCompletion API.
        
        Args:
            prompt (str): The user prompt string.
        
        Returns:
            str: The response text from the LLM.
        """
        response = self.openai.ChatCompletion.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=1000,
            temperature=0.0,
        )
        return response.choices[0].message.content