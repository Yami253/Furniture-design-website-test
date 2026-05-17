import pytest
from page.home_page import HomePage
from base.base_page import BasePage
from common.excel_utils import read_excel
from common.log_utils import logger

# 读取登录UI测试数据
login_ui_test_data = read_excel("./data/ui_test_data.xlsx", "login_ui_test_data")

@pytest.mark.ui
@pytest.mark.user
@pytest.mark.parametrize("username, password, expected_result, expected_msg", login_ui_test_data)
def test_user_login_ui(driver, setup_teardown, username, password, expected_result, expected_msg):
    # 1. 进入登录页
    base_page = BasePage(driver)
    login_url = "登录页URL"
    base_page.switch_to_url(login_url)
    logger.info(f"进入登录页：{login_url}")

    # 2. 输入用户名、密码并登录
    username_locator = ("id", "username")
    password_locator = ("id", "password")
    login_button = ("xpath", "//button[text()='登录']")
    error_msg_locator = ("class_name", "error-msg")

    base_page.input_text(username_locator, username, "login_ui")
    base_page.input_text(password_locator, password, "login_ui")
    base_page.click_element(login_button, "login_ui")

    # 3. 校验登录结果
    if expected_result == "success":
        # 登录成功：跳转至首页
        home_page = HomePage(driver)
        home_entry = ("xpath", "//a[text()='首页']")
        base_page.locate_element(home_entry, "login_success_check")
        assert "home" in base_page.get_current_url(), "登录成功未跳转至首页"
        logger.info(f"登录成功UI用例通过：用户名={username}")
    else:
        # 登录失败：显示错误提示
        error_msg = base_page.get_element_text(error_msg_locator, "login_fail_check")
        assert expected_msg in error_msg, f"错误提示不符合预期：实际{error_msg}，预期{expected_msg}"
        assert login_url in base_page.get_current_url(), "登录失败不应跳转页面"
        logger.info(f"登录失败UI用例通过：用户名={username}，提示={error_msg}")