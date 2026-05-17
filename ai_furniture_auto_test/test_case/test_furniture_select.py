import pytest
from page.home_page import HomePage
from page.ai_design_page import AiDesignPage
from page.furniture_select_page import FurnitureSelectPage
from common.excel_utils import read_excel
from common.log_utils import logger

# 读取Excel中的家具选型测试数据
furniture_ui_test_data = read_excel("./data/ui_test_data.xlsx", "furniture_ui_test_data")

@pytest.mark.ui
@pytest.mark.furniture
@pytest.mark.parametrize("category, furniture_name, expected_count", furniture_ui_test_data)
def test_furniture_select_add(driver, login_fixture, setup_teardown, category, furniture_name, expected_count):
    # 1. 进入AI设计页并生成基础方案
    home_page = HomePage(driver)
    home_page.open_home_page()
    home_page.click_ai_design_entry()

    ai_design_page = AiDesignPage(driver)
    ai_design_page.select_room_type("两室一厅")
    ai_design_page.select_style("北欧风")
    ai_design_page.input_area(80)
    ai_design_page.click_generate_scheme()
    logger.info("基础AI方案生成完成，进入家具选型环节")

    # 2. 进入家具选型页（假设方案生成后有"家具选型"入口）
    furniture_entry = (By.XPATH, "//button[text()='家具选型']")
    ai_design_page.click_element(furniture_entry, "furniture_select_entry")

    # 3. 选择家具分类+具体家具，添加到方案
    furniture_page = FurnitureSelectPage(driver)
    furniture_page.select_furniture_category(category, "furniture_category_select")
    furniture_page.select_furniture_item(furniture_name, "furniture_item_select")
    furniture_page.add_to_scheme("furniture_add_to_scheme")

    # 4. 校验家具添加成功（数量符合预期）
    actual_count = furniture_page.get_furniture_count("furniture_count_check")
    assert actual_count == expected_count, \
        f"家具添加失败：预期数量{expected_count}，实际数量{actual_count}"
    logger.info(f"家具选型UI用例通过：分类={category}，家具={furniture_name}，添加后数量={actual_count}")

@pytest.mark.ui
@pytest.mark.furniture
def test_furniture_select_multiple_add(driver, login_fixture, setup_teardown):
    # 测试批量添加多种家具
    home_page = HomePage(driver)
    home_page.open_home_page()
    home_page.click_ai_design_entry()

    ai_design_page = AiDesignPage(driver)
    ai_design_page.select_room_type("三室一厅")
    ai_design_page.select_style("极简风")
    ai_design_page.input_area(120)
    ai_design_page.click_generate_scheme()

    # 进入家具选型页
    furniture_entry = (By.XPATH, "//button[text()='家具选型']")
    ai_design_page.click_element(furniture_entry, "furniture_multiple_entry")

    furniture_page = FurnitureSelectPage(driver)
    # 批量添加3种不同家具
    furniture_list = [
        ("沙发", "北欧风三人沙发", 1),
        ("餐桌", "实木圆形餐桌", 2),
        ("床", "极简布艺双人床", 3)
    ]
    for category, name, expected_count in furniture_list:
        furniture_page.select_furniture_category(category)
        furniture_page.select_furniture_item(name)
        furniture_page.add_to_scheme()
        actual_count = furniture_page.get_furniture_count()
        assert actual_count == expected_count, f"批量添加家具失败：{name}未生效"

    logger.info("批量添加家具UI用例通过，共添加3种家具")