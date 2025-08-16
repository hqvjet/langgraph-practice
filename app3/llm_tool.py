from openai import OpenAI
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate, FewShotChatMessagePromptTemplate
import json

from app3.context import State, AI_TEMPLATE, FEWSHOT_EXAMPLES
class OpenAILLM:
    def __init__(self, api_key: str, model_name: str):
        self.api_key = api_key
        self.model_name = model_name
        self.client = OpenAI(api_key=self.api_key)
        self.chain = self.build_chain()

    def build_chain(self):
        example_prompt = ChatPromptTemplate.from_messages(
            [
                ("user", "{input}"),
                ("assistant", "{output}"),
            ]
        )

        fewshot_prompt = FewShotChatMessagePromptTemplate(
            examples=FEWSHOT_EXAMPLES,
            example_prompt=example_prompt
        )

        final_prompt = ChatPromptTemplate.from_messages(
            [
                ('system', AI_TEMPLATE),
                fewshot_prompt,
                ('user', '{input}')
            ]
        )

        # LangChain LLM for structured output
        llm = ChatOpenAI(
            model_name=self.model_name,
            openai_api_key=self.api_key
        )

        print(final_prompt.format(input='Ai là người sáng tạo ra python ?'))
        return final_prompt | llm

    def run(self, message: list) -> dict:
        user_message = message[-1]['content']
        print(f"User message: {user_message}")
        json_string = self.chain.invoke({"input": user_message})
        json_string = json_string.content
        print(f"Json string: {json_string}")
        return json_string