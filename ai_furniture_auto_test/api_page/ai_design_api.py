from api_base.api_request import ApiRequest
from common.log_utils import logger

class AiDesignApi:
    def __init__(self, env="test"):
        self.api = ApiRequest(env=env)
        self.generate_scheme_url = "/api/v1/ai/design/generate"
        self.scheme_detail_url = "/api/v1/ai/design/detail"

    def generate_design_scheme(self, room_type, style, area, budget=150000, user_id="test_user_001", keywords=None):
        request_data = {
            "room_type": room_type,
            "style": style,
            "area": area,
            "budget": budget,
            "user_id": user_id,
            "keywords": keywords or []
        }
        logger.info(f"调用AI生成方案接口，参数：{request_data}")
        return self.api.post(
            url=self.generate_scheme_url,
            json=request_data,
            is_ai_interface=True
        )

    def get_scheme_detail(self, scheme_id, user_id="test_user_001"):
        params = {
            "scheme_id": scheme_id,
            "user_id": user_id
        }
        logger.info(f"调用方案详情接口，方案ID：{scheme_id}，用户ID：{user_id}")
        return self.api.get(url=self.scheme_detail_url, params=params)