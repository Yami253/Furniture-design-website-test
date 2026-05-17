import pytest
from api_page.scheme_api import SchemeApi
from api_page.ai_design_api import AiDesignApi
from common.log_utils import logger

@pytest.mark.api
@pytest.mark.scheme
class TestSchemeApi:
    @pytest.fixture(scope="class")
    def init_scheme(self):
        # 前置：生成一个测试方案
        ai_api = AiDesignApi()
        scheme_response = ai_api.generate_design_scheme(
            room_type="两室一厅",
            style="北欧风",
            area=80
        )
        scheme_id = scheme_response["data"]["scheme_id"]
        yield scheme_id
        # 后置：删除测试方案
        scheme_api = SchemeApi()
        scheme_api.delete_scheme(scheme_id)
        logger.info(f"清理测试方案：{scheme_id}")

    def test_save_scheme(self, init_scheme):
        scheme_id = init_scheme
        scheme_api = SchemeApi()
        response = scheme_api.save_scheme(scheme_id, scheme_name="接口测试方案")
        assert response["code"] == 200, f"方案保存失败：{response['msg']}"
        assert response["data"]["scheme_name"] == "接口测试方案", "方案名称保存错误"
        logger.info(f"方案保存接口用例通过：{scheme_id}")

    def test_share_scheme(self, init_scheme):
        scheme_id = init_scheme
        scheme_api = SchemeApi()
        response = scheme_api.share_scheme(scheme_id)
        assert response["code"] == 200, f"方案分享失败：{response['msg']}"
        assert "share_url" in response["data"], "分享链接未返回"
        logger.info(f"方案分享接口用例通过：{scheme_id}")

    def test_delete_scheme(self, init_scheme):
        scheme_id = init_scheme
        scheme_api = SchemeApi()
        response = scheme_api.delete_scheme(scheme_id)
        assert response["code"] == 200, f"方案删除失败：{response['msg']}"
        # 校验删除后查询不到
        detail_response = scheme_api.get_scheme_detail(scheme_id)
        assert detail_response["code"] == 404, "方案删除后仍可查询"
        logger.info(f"方案删除接口用例通过：{scheme_id}")