import pytest
from page.home_page import HomePage
from page.keyword_generate_page import KeywordGeneratePage
from common.excel_utils import read_excel
from common.keyword_utils import check_keyword_match
from common.log_utils import logger

keyword_ui_test_data = read_excel("./data/ui_test_data.xlsx", "keyword_ui_test_data")

@pytest.mark.ui
@pytest.mark.ai
@pytest.mark.parametrize("user_prompt, expected_keywords", keyword_ui_test_data)
def test_keyword_generate_ui(driver, setup_teardown, user_prompt, expected_keywords):
    home_page = HomePage(driver)
    home_page.open_home_page()
    home_page.click_keyword_generate_entry()

    keyword_page = KeywordGeneratePage(driver)
    keyword_page.input_user_prompt(user_prompt, case_name=f"keyword_{user_prompt}")
    keyword_page.click_generate_keyword(case_name=f"keyword_{user_prompt}")

    generated_keywords = keyword_page.get_generated_keywords(case_name=f"keyword_{user_prompt}")
    assert len(generated_keywords) > 0, "UI未生成任何关键词"
    assert check_keyword_match(generated_keywords, expected_keywords.split("、")), \
        f"生成关键词{generated_keywords}与预期{expected_keywords}匹配失败"

    keyword_page.apply_keywords_to_design(case_name=f"keyword_{user_prompt}")
    assert "ai-design" in keyword_page.get_current_url(), "应用关键词后未跳转至AI设计页"

    logger.info(f"关键词生成UI用例通过：提示词={user_prompt}")