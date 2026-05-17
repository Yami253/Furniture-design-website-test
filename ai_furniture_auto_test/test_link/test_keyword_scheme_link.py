import pytest
import jsonpath
from page.home_page import HomePage
from page.keyword_generate_page import KeywordGeneratePage
from page.ai_design_page import AiDesignPage
from api_page.ai_design_api import AiDesignApi
from common.log_utils import logger

@pytest.mark.link
@pytest.mark.ai
def test_keyword_scheme_link(driver, setup_teardown):
    home_page = HomePage(driver)
    home_page.open_home_page()
    home_page.click_keyword_generate_entry()

    keyword_page = KeywordGeneratePage(driver)
    user_prompt = "小清新两居室"
    keyword_page.input_user_prompt(user_prompt, case_name="keyword_scheme_link")
    keyword_page.click_generate_keyword(case_name="keyword_scheme_link")
    ui_keywords = keyword_page.get_generated_keywords(case_name="keyword_scheme_link")
    keyword_page.apply_keywords_to_design(case_name="keyword_scheme_link")

    ai_design_page = AiDesignPage(driver)
    ai_design_page.select_room_type("两室一厅", case_name="keyword_scheme_link")
    ai_design_page.input_area(80, case_name="keyword_scheme_link")
    ai_design_page.click_generate_scheme(case_name="keyword_scheme_link")
    ui_scheme_id = ai_design_page.get_generated_scheme_id(case_name="keyword_scheme_link")

    ai_api = AiDesignApi()
    scheme_detail = ai_api.get_scheme_detail(ui_scheme_id)
    api_keywords = jsonpath.jsonpath(scheme_detail, "$.data.keywords")[0]
    api_style = jsonpath.jsonpath(scheme_detail, "$.data.style")[0]

    assert set(ui_keywords).issubset(set(api_keywords)), \
        f"UI关键词{ui_keywords}与接口关键词{api_keywords}不一致"
    assert api_style == "北欧风", f"接口返回风格{api_style}与预期不一致"
    logger.info(f"关键词-方案联动用例通过：方案ID={ui_scheme_id}")