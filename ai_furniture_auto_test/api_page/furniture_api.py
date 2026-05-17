from api_base.api_request import ApiRequest
from common.log_utils import logger

class FurnitureApi:
    def __init__(self, env="test"):
        self.api = ApiRequest(env=env)
        self.select_furniture_url = "/api/v1/furniture/select"
        self.get_furniture_list_url = "/api/v1/furniture/list"
        self.remove_furniture_url = "/api/v1/furniture/remove"

    def select_furniture(self, scheme_id, furniture_id, user_id="test_user_001"):
        """选择家具并添加到方案"""
        request_data = {
            "scheme_id": scheme_id,
            "user_id": user_id,
            "furniture_id": furniture_id,
            "count": 1
        }
        logger.info(f"调用添加家具接口：方案ID={scheme_id}，家具ID={furniture_id}")
        return self.api.post(
            url=self.select_furniture_url,
            json=request_data
        )

    def get_furniture_list(self, scheme_id, user_id="test_user_001"):
        """查询方案中的家具列表"""
        params = {
            "scheme_id": scheme_id,
            "user_id": user_id
        }
        logger.info(f"调用查询家具列表接口：方案ID={scheme_id}")
        return self.api.get(url=self.get_furniture_list_url, params=params)

    def remove_furniture(self, scheme_id, furniture_id, user_id="test_user_001"):
        """从方案中移除家具"""
        request_data = {
            "scheme_id": scheme_id,
            "user_id": user_id,
            "furniture_id": furniture_id
        }
        logger.info(f"调用移除家具接口：方案ID={scheme_id}，家具ID={furniture_id}")
        return self.api.post(url=self.remove_furniture_url, json=request_data)