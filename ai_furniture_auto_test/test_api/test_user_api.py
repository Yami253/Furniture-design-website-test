import pytest
import jsonpath
from api_page.user_api import UserApi
from common.log_utils import logger
from common.yaml_utils import read_yaml

# 读取用户测试数据
user_config = read_yaml("./data/config.yaml")["user"]
user_test_data = [
    (user_config["username"], user_config["password"], 200),  # 有效账号
    ("invalid_user", "123456", 401),  # 无效用户名
    (user_config["username"], "wrong_password", 401),  # 错误密码
    ("", "", 400)  # 空参数
]


@pytest.mark.api
@pytest.mark.user
class TestUserApi:
    @pytest.fixture(scope="class")
    def init_login(self):
        """前置：用户登录获取token"""
        user_api = UserApi()
        login_response = user_api.user_login(
            username=user_config["username"],
            password=user_config["password"]
        )
        token = jsonpath.jsonpath(login_response, "$.data.token")[0]
        assert token, "登录失败，未获取到token"
        logger.info("用户登录成功，获取token：{}".format(token[:10] + "..."))
        yield token
        """后置：用户退出登录"""
        logout_response = user_api.user_logout(token)
        assert logout_response["code"] == 200, f"退出登录失败：{logout_response['msg']}"
        logger.info("用户退出登录成功")

    @pytest.mark.parametrize("username, password, expected_code", user_test_data)
    def test_user_login(self, username, password, expected_code):
        user_api = UserApi()
        login_response = user_api.user_login(username, password)
        assert login_response["code"] == expected_code, \
            f"登录接口状态码异常：预期{expected_code}，实际{login_response['code']}"

        if expected_code == 200:
            # 有效登录校验token和用户信息
            token = jsonpath.jsonpath(login_response, "$.data.token")[0]
            username_return = jsonpath.jsonpath(login_response, "$.data.username")[0]
            assert token, "登录成功但未返回token"
            assert username_return == username, f"返回用户名与输入不一致：{username_return}"
            logger.info(f"有效登录用例通过：用户名={username}")
        else:
            # 异常登录校验错误提示
            assert "失败" in login_response["msg"], f"错误提示不符合预期：{login_response['msg']}"
            logger.info(f"异常登录用例通过：用户名={username}，密码={password}")

    def test_get_user_info(self, init_login):
        token = init_login
        user_api = UserApi()
        info_response = user_api.get_user_info(token)
        assert info_response["code"] == 200, f"查询用户信息失败：{info_response['msg']}"

        # 校验返回的用户信息完整性
        user_info = info_response["data"]
        assert user_info["username"] == user_config["username"], "用户名不一致"
        assert user_info.get("nickname"), "用户昵称未返回"
        assert user_info.get("role") in ["user", "admin"], "用户角色异常"
        logger.info("查询用户信息接口用例通过")

    def test_update_user_info(self, init_login):
        token = init_login
        user_api = UserApi()
        new_nickname = "测试昵称_更新"
        new_phone = "13800138000"

        # 1. 更新用户昵称和手机号
        update_response = user_api.update_user_info(token, new_nickname, new_phone)
        assert update_response["code"] == 200, f"更新用户信息失败：{update_response['msg']}"
        assert update_response["data"]["nickname"] == new_nickname, "昵称更新未生效"
        assert update_response["data"]["phone"] == new_phone, "手机号更新未生效"

        # 2. 校验更新后的数据
        info_response = user_api.get_user_info(token)
        assert info_response["data"]["nickname"] == new_nickname, "查询不到更新后的昵称"
        assert info_response["data"]["phone"] == new_phone, "查询不到更新后的手机号"
        logger.info("更新用户信息接口用例通过")

    def test_get_user_info_with_invalid_token(self):
        """测试无效token查询用户信息（异常场景）"""
        user_api = UserApi()
        invalid_token = "invalid_token_123456"
        info_response = user_api.get_user_info(invalid_token)
        assert info_response["code"] == 401, f"预期401错误，实际{info_response['code']}"
        assert "token" in info_response["msg"].lower(), f"错误提示不符合预期：{info_response['msg']}"
        logger.info("无效token查询用户信息异常用例通过")