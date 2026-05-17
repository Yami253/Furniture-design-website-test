from api_base.api_request import ApiRequest
from common.log_utils import logger

class SchemeApi:
    def __init__(self, env="test"):
        self.api = ApiRequest(env=env)
        self.save_scheme_url = "/api/v1/scheme/save"
        self.share_scheme_url = "/api/v1/scheme/share"
        self.delete_scheme_url = "/api/v1/scheme/delete"

    def save_scheme(self, scheme_id, user_id="test_user_001", scheme_name="测试方案"):
        request_data = {
            "scheme_id": scheme_id,
            "user_id": user_id,
            "scheme_name": scheme_name
        }
        logger.info(f"调用保存方案接口，方案ID：{scheme_id}")
        return self.api.post(url=self.save_scheme_url, json=request_data)

    def share_scheme(self, scheme_id, user_id="test_user_001"):
        request_data = {
            "scheme_id": scheme_id,
            "user_id": user_id,
            "expire_time": 86400
        }
        logger.info(f"调用分享方案接口，方案ID：{scheme_id}")
        return self.api.post(url=self.share_scheme_url, json=request_data)

    def delete_scheme(self, scheme_id, user_id="test_user_001"):
        request_data = {
            "scheme_id": scheme_id,
            "user_id": user_id
        }
        logger.info(f"调用删除方案接口，方案ID：{scheme_id}")
        return self.api.post(url=self.delete_scheme_url, json=request_data)