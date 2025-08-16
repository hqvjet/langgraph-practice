from langgraph.graph import StateGraph, START, END
from dotenv import load_dotenv
import os

from utils import save_architecture
from app3.context import State
from app3.agents import SimpleChatBot, Orchestrator, S3Uploader
from app3.llm_tool import OpenAILLM

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

llm = OpenAILLM(api_key=api_key, model_name='gpt-5-nano')
chatbot = SimpleChatBot(llm=llm)
uploader = S3Uploader(bucket_name='pathlight-datalake')
orchestrator = Orchestrator()
graph = StateGraph(State)

graph.add_node('chatbot', chatbot)
graph.add_node('s3_uploader', uploader)
graph.add_node('orchestrator', lambda state:state)

graph.add_edge(START, 'orchestrator')
graph.add_conditional_edges('orchestrator', path=orchestrator, path_map={
    'chatbot': 'chatbot',
    's3': 's3_uploader',
    'end': END
})
graph.add_edge('chatbot', 'orchestrator')
graph.add_edge('s3_uploader', 'orchestrator')

app = graph.compile()

save_architecture(app, filename='app3_architecture.png')

user_input = 'ai là người sáng tạo ra python ?'
app.invoke({"messages": [{"role": "user", "content": user_input}]})
print('success appended !')
