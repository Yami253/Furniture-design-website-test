from api_base.api_request import ApiRequest
from common.log_utils import logger

class KeywordGenerateApi:
    def __init__(self, env="test"):
        self.api = ApiRequest(env=env)
        self.keyword_generate_url = "/api/v1/ai/keyword/generate"

    def generate_keyword(self, user_prompt, user_id="test_user_001"):
        request_data = {
            "user_prompt": user_prompt,
            "user_id": user_id,
            "scene": "装修设计"
        }
        logger.info(f"调用AI关键词生成接口，用户提示词：{user_prompt}，用户ID：{user_id}")
        return self.api.post(
            url=self.keyword_generate_url,
            json=request_data,
            is_ai_interface=True
        )