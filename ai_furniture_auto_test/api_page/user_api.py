from api_base.api_request import ApiRequest
from common.log_utils import logger

class UserApi:
    def __init__(self, env="test"):
        self.api = ApiRequest(env=env)
        self.login_url = "登录URL"
        self.user_info_url = "/api/v1/user/info"
        self.logout_url = "登出URL"
        self.update_user_info_url = "/api/v1/user/update"

    def user_login(self, username, password):
        """用户登录接口"""
        request_data = {
            "username": username,
            "password": password
        }
        logger.info(f"调用用户登录接口：用户名={username}")
        return self.api.post(url=self.login_url, json=request_data)

    def get_user_info(self, token):
        """查询用户信息接口（需登录态）"""
        headers = {
            "Authorization": f"Bearer {token}"
        }
        logger.info("调用查询用户信息接口")
        return self.api.get(url=self.user_info_url, headers=headers)

    def user_logout(self, token):
        """用户退出登录接口"""
        headers = {
            "Authorization": f"Bearer {token}"
        }
        logger.info("调用用户退出登录接口")
        return self.api.post(url=self.logout_url, headers=headers)

    def update_user_info(self, token, nickname=None, phone=None):
        """更新用户信息接口（需登录态）"""
        headers = {
            "Authorization": f"Bearer {token}"
        }
        request_data = {}
        if nickname:
            request_data["nickname"] = nickname
        if phone:
            request_data["phone"] = phone
        logger.info(f"调用更新用户信息接口：{request_data}")
        return self.api.post(url=self.update_user_info_url, json=request_data, headers=headers)