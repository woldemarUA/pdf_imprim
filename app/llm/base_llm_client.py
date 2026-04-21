class BaseLLMClient:
    def generate(self, prompt: str) -> str:
        """
        Abstract method to generate a response from the LLM.
        
        Args:
            prompt (str): The prompt or input text to send to the LLM.
        
        Returns:
            str: The LLM's response text.
        """
        raise NotImplementedError("generate() must be implemented by subclasses.")