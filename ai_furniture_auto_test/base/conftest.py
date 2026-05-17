import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from common.yaml_utils import read_yaml
from common.log_utils import logger

config = read_yaml("./data/config.yaml")

@pytest.fixture(scope="session")
def driver():
    logger.info("开始初始化浏览器...")
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    yield driver
    logger.info("关闭浏览器...")
    driver.quit()

@pytest.fixture(scope="module")
def login_fixture(driver):
    logger.info("执行登录前置操作...")
    driver.get(f"{config['ui']['test_url']}/login")
    username_input = ("id", "username")
    password_input = ("id", "password")
    login_button = ("xpath", "//button[text()='登录']")

    from base.base_page import BasePage
    base_page = BasePage(driver)
    base_page.input_text(username_input, config["user"]["username"], "login_fixture")
    base_page.input_text(password_input, config["user"]["password"], "login_fixture")
    base_page.click_element(login_button, "login_fixture")

    assert config["ui"]["test_url"] in base_page.get_current_url(), "登录失败，未跳转至首页"
    logger.info("登录前置操作执行成功")
    yield driver
    logger.info("登录后置操作：无")

@pytest.fixture(scope="function")
def setup_teardown(driver):
    yield
    logger.info("刷新页面，清理用例残留状态...")
    driver.refresh()