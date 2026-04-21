def get_llm_client(llm_client:str, api_key:str):
    if llm_client == "openai":
        from app.llm.openai_client import OpenAIClient
    
        return OpenAIClient(api_key=api_key)
    elif llm_name == "anthropic":
        # from anthropic_client import AnthropicClient
        # return AnthropicClient(api_key)
        raise NotImplementedError("Anthropic client not implemented yet.")
    else:
        raise ValueError(f"Unsupported LLM client: {llm_client}")