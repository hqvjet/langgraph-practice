from app3.context import State
import boto3
import json
import os

class Orchestrator:
    def __init__(self):
        pass

    def __call__(self, state: State) -> State:
        file_name = state.get('file_name')
        file_content = state.get('file_content')
        bucket_name = state.get('bucket_name')
        print(f"[State]: {state}")

        if not file_name and not file_content:
            print('[Orchestrator] Using Chatbot!')
            return 'chatbot'
        elif file_name and file_content and not bucket_name:
            print('[Orchestrator] Using S3 Uploader!')
            return 's3'
        else:
            print('[Orchestrator] Ending conversation!')
            return 'end'

class SimpleChatBot:
    def __init__(self, llm):
        self.llm = llm

    def chat(self, message: list) -> str:
        response = self.llm.run(message)
        return response

    def __call__(self, state: State) -> State:
        bot_response = self.chat(state['messages'])
        dict_response = json.loads(bot_response)

        # print(type(dict_response), dict_response)
        state['file_name'] = dict_response.get('file_name', "")
        state['file_content'] = dict_response.get('file_content', "")
        return state

class S3Uploader:
    def __init__(self, bucket_name: str):
        self.bucket_name = bucket_name
        self.client = boto3.client(
            's3', 
            region_name='ap-southeast-1',
            aws_access_key_id=os.getenv("AWS_ACCESS_KEY_ID"),
            aws_secret_access_key=os.getenv("AWS_SECRET_ACCESS_KEY")
        )

    def __call__(self, state: State) -> State:
        # Upload to S3 using the provided state
        file_name = state.get('file_name') or ""
        file_content = state.get('file_content') or ""
        if file_name and file_content:
            print(f"Uploading {file_name} to S3 bucket {self.bucket_name}")
            self.client.put_object(Bucket=self.bucket_name, Key=file_name, Body=file_content)
        else:
            print("No file_name or file_content provided. Skipping upload.")

        state['bucket_name'] = self.bucket_name
        return state