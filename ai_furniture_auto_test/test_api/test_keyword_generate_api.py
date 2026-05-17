import pytest
import jsonpath
from api_page.keyword_generate_api import KeywordGenerateApi
from data.api_test_data import keyword_test_data
from common.keyword_utils import check_keyword_match
from common.log_utils import logger

@pytest.mark.api
@pytest.mark.ai
@pytest.mark.parametrize("user_prompt, expected_keywords, expected_code", keyword_test_data)
def test_keyword_generate_api(user_prompt, expected_keywords, expected_code):
    keyword_api = KeywordGenerateApi()
    response = keyword_api.generate_keyword(user_prompt)

    assert response["code"] == expected_code, f"预期状态码{expected_code}，实际{response['code']}"

    if expected_code == 200:
        generated_keywords = jsonpath.jsonpath(response, "$.data.keywords")[0]
        assert generated_keywords and len(generated_keywords) > 0, "未生成有效关键词"
        assert check_keyword_match(generated_keywords, expected_keywords), \
            f"生成关键词{generated_keywords}与预期{expected_keywords}匹配失败"
        logger.info(f"关键词生成接口用例通过：提示词={user_prompt}")
    else:
        assert "不能为空" in response["msg"] or "不支持" in response["msg"], \
            f"错误提示信息不符合预期：{response['msg']}"
        logger.info(f"关键词生成接口异常用例通过：提示词={user_prompt}")