from langchain_mistralai import ChatMistralAI

api_key = 'vdYGoh4NLQk5NFOy785jvKV4WYC124U4'
llm = ChatMistralAI(
    model_name="mistral-small-latest", 
    temperature=0.1,
    api_key=api_key)
llm_narrator = ChatMistralAI(model_name="mistral-large-latest", 
                             temperature=0.7,
                             api_key=api_key)