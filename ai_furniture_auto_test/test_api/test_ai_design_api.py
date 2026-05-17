import pytest
import jsonpath
from api_page.ai_design_api import AiDesignApi
from data.api_test_data import ai_design_test_data
from common.log_utils import logger

@pytest.mark.api
@pytest.mark.ai
@pytest.mark.parametrize("room_type, style, area, budget, expected_code, expected_msg", ai_design_test_data)
def test_ai_design_api(room_type, style, area, budget, expected_code, expected_msg):
    ai_api = AiDesignApi()
    response = ai_api.generate_design_scheme(
        room_type=room_type,
        style=style,
        area=area,
        budget=budget
    )

    assert response["code"] == expected_code, f"预期状态码{expected_code}，实际{response['code']}"
    assert expected_msg in response["msg"], f"预期提示{expected_msg}，实际{response['msg']}"

    if expected_code == 200:
        scheme_id = jsonpath.jsonpath(response, "$.data.scheme_id")[0]
        assert scheme_id and len(scheme_id) > 0, "未返回有效方案ID"

        scheme_detail = ai_api.get_scheme_detail(scheme_id)
        assert scheme_detail["code"] == 200, "方案详情查询失败"
        assert scheme_detail["data"]["room_type"] == room_type, "方案户型与请求不一致"
        assert scheme_detail["data"]["style"] == style, "方案风格与请求不一致"
        logger.info(f"AI设计接口用例通过：方案ID={scheme_id}")