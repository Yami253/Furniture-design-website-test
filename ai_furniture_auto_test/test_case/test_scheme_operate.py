import pytest
from page.home_page import HomePage
from page.scheme_detail_page import SchemeDetailPage
from api_page.scheme_api import SchemeApi
from common.log_utils import logger

@pytest.mark.ui
@pytest.mark.scheme
def test_scheme_share_delete(driver, login_fixture, setup_teardown):
    # 1. 进入我的方案页
    home_page = HomePage(driver)
    home_page.open_home_page()
    home_page.click_my_scheme_entry()

    # 2. 选择第一个方案进入详情页（假设已有测试方案）
    scheme_item = (By.XPATH, "//div[@class='scheme-item']//a")
    home_page.click_element(scheme_item, "scheme_operate")

    # 3. 测试分享功能
    scheme_detail_page = SchemeDetailPage(driver)
    share_link = scheme_detail_page.get_share_link("scheme_share")
    assert "http" in share_link and len(share_link) > 20, f"分享链接无效：{share_link}"

    # 4. 测试删除功能
    scheme_id = driver.current_url.split("/")[-1]  # 从URL获取方案ID
    scheme_detail_page.delete_scheme(scheme_id, "scheme_delete")

    # 5. 校验列表无该方案
    assert scheme_detail_page.locate_element(scheme_detail_page.SCHEME_LIST_EMPTY).is_displayed(), \
        "方案删除后列表仍显示该方案"
    logger.info(f"方案分享+删除用例通过：方案ID={scheme_id}")