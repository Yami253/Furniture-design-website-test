import pytest
from page.home_page import HomePage
from page.ai_design_page import AiDesignPage
from common.excel_utils import read_excel
from common.log_utils import logger

ai_design_ui_test_data = read_excel("./data/ui_test_data.xlsx", "ai_design_ui_test_data")

@pytest.mark.ui
@pytest.mark.ai
@pytest.mark.parametrize("room_type, style, area, budget, expected_style", ai_design_ui_test_data)
def test_ai_design_ui(driver, setup_teardown, room_type, style, area, budget, expected_style):
    home_page = HomePage(driver)
    home_page.open_home_page()
    home_page.click_ai_design_entry()

    ai_design_page = AiDesignPage(driver)
    ai_design_page.select_room_type(room_type, case_name=f"ai_design_{room_type}")
    ai_design_page.select_style(style, case_name=f"ai_design_{room_type}")
    ai_design_page.input_area(area, case_name=f"ai_design_{room_type}")
    ai_design_page.input_budget(budget, case_name=f"ai_design_{room_type}")
    ai_design_page.click_generate_scheme(case_name=f"ai_design_{room_type}")

    assert ai_design_page.locate_element(ai_design_page.SCHEME_PREVIEW).is_displayed(), \
        "方案预览区域未显示"
    scheme_id = ai_design_page.get_generated_scheme_id(case_name=f"ai_design_{room_type}")
    assert scheme_id and len(scheme_id) > 0, "未获取到方案ID"
    assert expected_style in ai_design_page.get_element_text(ai_design_page.SCHEME_STYLE), \
        f"方案风格不符合预期，实际：{ai_design_page.get_element_text(ai_design_page.SCHEME_STYLE)}"

    ai_design_page.save_scheme(case_name=f"ai_design_{room_type}")

    logger.info(f"AI设计UI用例通过：方案ID={scheme_id}")