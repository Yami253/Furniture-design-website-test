import pytest
import jsonpath
from page.home_page import HomePage
from page.ai_design_page import AiDesignPage
from page.furniture_select_page import FurnitureSelectPage
from api_page.furniture_api import FurnitureApi
from common.log_utils import logger

@pytest.mark.link
@pytest.mark.furniture
def test_furniture_select_link(driver, login_fixture, setup_teardown):
    # 1. UI操作：生成方案+添加家具
    home_page = HomePage(driver)
    home_page.open_home_page()
    home_page.click_ai_design_entry()

    ai_design_page = AiDesignPage(driver)
    ai_design_page.select_room_type("两室一厅")
    ai_design_page.select_style("北欧风")
    ai_design_page.input_area(80)
    ai_design_page.click_generate_scheme()
    scheme_id = ai_design_page.get_generated_scheme_id()  # 获取UI生成的方案ID

    # 进入家具选型页并添加家具
    furniture_entry = (By.XPATH, "//button[text()='家具选型']")
    ai_design_page.click_element(furniture_entry, "furniture_link_entry")

    furniture_page = FurnitureSelectPage(driver)
    category = "沙发"
    furniture_name = "北欧风三人沙发"
    furniture_page.select_furniture_category(category)
    furniture_page.select_furniture_item(furniture_name)
    furniture_page.add_to_scheme()
    ui_furniture_count = furniture_page.get_furniture_count()

    # 2. 接口校验：家具添加状态一致
    furniture_api = FurnitureApi()
    list_response = furniture_api.get_furniture_list(scheme_id)
    assert list_response["code"] == 200, "接口查询家具列表失败"

    # 校验接口返回的家具名称、数量与UI一致
    api_furniture_name = jsonpath.jsonpath(list_response, "$.data.furniture_list[0].name")[0]
    api_furniture_count = len(jsonpath.jsonpath(list_response, "$.data.furniture_list[*]"))

    assert api_furniture_name == furniture_name, \
        f"前后端家具名称不一致：UI={furniture_name}，接口={api_furniture_name}"
    assert api_furniture_count == ui_furniture_count, \
        f"前后端家具数量不一致：UI={ui_furniture_count}，接口={api_furniture_count}"

    # 3. 接口操作：移除家具，UI校验
    furniture_id = jsonpath.jsonpath(list_response, "$.data.furniture_list[0].furniture_id")[0]
    furniture_api.remove_furniture(scheme_id, furniture_id)

    # UI刷新后校验家具已移除
    driver.refresh()
    ui_furniture_count_after_remove = furniture_page.get_furniture_count()
    assert ui_furniture_count_after_remove == 0, "接口移除家具后，UI未同步更新"

    logger.info(f"家具选型前后端联动用例通过：方案ID={scheme_id}")

    # 清理：删除测试方案
    from api_page.scheme_api import SchemeApi
    SchemeApi().delete_scheme(scheme_id)