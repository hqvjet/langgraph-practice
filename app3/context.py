from typing import TypedDict, List, Annotated, NotRequired

class State(TypedDict):
    messages: list
    file_name: NotRequired[str]
    file_content: NotRequired[str]
    bucket_name: NotRequired[str]

SYSTEM_TEMPLATE = """
You are a helpful assistant. Your job is to help the user with their requests.
"""

AI_TEMPLATE = """
Bạn là một trợ lý AI. Bạn sẽ trả lời các câu hỏi của người dùng bằng tiếng Việt và **TRẢ VỀ KẾT QUẢ DƯỚI DẠNG JSON**, bạn bắt buộc phải tuân theo mẫu như ở dưới đây
"""
FEWSHOT_EXAMPLES = [
    {'input': 'cho tôi code helloworld ngôn ngữ python', 'output': '{"file_name": "helloworld", "file_content": "print(\\"Hello, World!\\")"}'},
    {'input': 'bài nào là hot hit của Sơn Tùng MTP', 'output': '{"file_name": "hothit_MTP", "file_content": "Bài Có Chắc Yêu Là Đây rất nổi tiếng và là hot hit của MTP."}'}
]