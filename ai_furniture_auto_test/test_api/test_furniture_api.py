import pytest
import jsonpath
from api_page.furniture_api import FurnitureApi
from api_page.ai_design_api import AiDesignApi
from common.log_utils import logger

# 预设家具ID（模拟实际接口返回的家具ID）
FURNITURE_ID_MAP = {
    "北欧风三人沙发": "furn_1001",
    "实木圆形餐桌": "furn_1002",
    "极简布艺双人床": "furn_1003"
}

@pytest.mark.api
@pytest.mark.furniture
class TestFurnitureApi:
    @pytest.fixture(scope="class")
    def init_scheme(self):
        # 前置：生成测试方案
        ai_api = AiDesignApi()
        scheme_response = ai_api.generate_design_scheme(
            room_type="两室一厅",
            style="北欧风",
            area=80
        )
        scheme_id = scheme_response["data"]["scheme_id"]
        yield scheme_id
        # 后置：清理方案（通过方案接口删除）
        from api_page.scheme_api import SchemeApi
        scheme_api = SchemeApi()
        scheme_api.delete_scheme(scheme_id)
        logger.info(f"清理测试方案：{scheme_id}")

    def test_select_furniture(self, init_scheme):
        scheme_id = init_scheme
        furniture_api = FurnitureApi()
        furniture_id = FURNITURE_ID_MAP["北欧风三人沙发"]

        # 1. 添加家具
        add_response = furniture_api.select_furniture(scheme_id, furniture_id)
        assert add_response["code"] == 200, f"添加家具失败：{add_response['msg']}"
        assert add_response["data"]["success"] is True, "添加家具状态异常"

        # 2. 查询家具列表，校验添加成功
        list_response = furniture_api.get_furniture_list(scheme_id)
        assert list_response["code"] == 200, "查询家具列表失败"
        furniture_list = jsonpath.jsonpath(list_response, "$.data.furniture_list[*].furniture_id")
        assert furniture_id in furniture_list, f"家具未添加到方案：{furniture_id}"
        logger.info(f"添加家具接口用例通过：方案ID={scheme_id}，家具ID={furniture_id}")

    def test_remove_furniture(self, init_scheme):
        scheme_id = init_scheme
        furniture_api = FurnitureApi()
        furniture_id = FURNITURE_ID_MAP["实木圆形餐桌"]

        # 1. 先添加家具
        furniture_api.select_furniture(scheme_id, furniture_id)

        # 2. 移除家具
        remove_response = furniture_api.remove_furniture(scheme_id, furniture_id)
        assert remove_response["code"] == 200, f"移除家具失败：{remove_response['msg']}"

        # 3. 校验家具已移除
        list_response = furniture_api.get_furniture_list(scheme_id)
        furniture_list = jsonpath.jsonpath(list_response, "$.data.furniture_list[*].furniture_id")
        assert furniture_id not in furniture_list, f"家具未从方案移除：{furniture_id}"
        logger.info(f"移除家具接口用例通过：方案ID={scheme_id}，家具ID={furniture_id}")

    def test_select_invalid_furniture(self, init_scheme):
        # 测试添加不存在的家具ID（异常场景）
        scheme_id = init_scheme
        furniture_api = FurnitureApi()
        invalid_furniture_id = "furn_9999"  # 无效ID

        add_response = furniture_api.select_furniture(scheme_id, invalid_furniture_id)
        assert add_response["code"] == 400, f"预期返回400错误，实际返回{add_response['code']}"
        assert "家具不存在" in add_response["msg"], f"错误提示不符合预期：{add_response['msg']}"
        logger.info("添加无效家具接口异常用例通过")