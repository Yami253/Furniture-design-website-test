import pytest
from page.home_page import HomePage
from page.ai_design_page import AiDesignPage
from api_page.scheme_api import SchemeApi
from common.log_utils import logger

@pytest.mark.link
@pytest.mark.scheme
def test_scheme_save_link(driver, login_fixture, setup_teardown):
    # 1. UI操作：生成并保存方案
    home_page = HomePage(driver)
    home_page.open_home_page()
    home_page.click_ai_design_entry()

    ai_design_page = AiDesignPage(driver)
    ai_design_page.select_room_type("两室一厅")
    ai_design_page.select_style("极简风")
    ai_design_page.input_area(90)
    ai_design_page.click_generate_scheme()
    scheme_id = ai_design_page.get_generated_scheme_id()
    ai_design_page.save_scheme()

    # 2. 接口校验：方案保存状态一致
    scheme_api = SchemeApi()
    scheme_detail = scheme_api.get_scheme_detail(scheme_id)
    assert scheme_detail["code"] == 200, f"接口查询方案失败：{scheme_id}"
    assert scheme_detail["data"]["style"] == "极简风", "前后端风格不一致"
    assert scheme_detail["data"]["is_saved"] is True, "UI保存后接口状态未更新"
    logger.info(f"方案保存前后端联动用例通过：{scheme_id}")

    # 3. 清理：删除测试方案
    scheme_api.delete_scheme(scheme_id)