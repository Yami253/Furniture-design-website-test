import os
from datetime import datetime
from common.log_utils import logger

def take_screenshot(driver, case_name):
    screenshot_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "screenshots")
    os.makedirs(screenshot_dir, exist_ok=True)

    screenshot_name = f"{case_name}_{datetime.now().strftime('%Y%m%d%H%M%S')}.png"
    screenshot_path = os.path.join(screenshot_dir, screenshot_name)

    try:
        driver.save_screenshot(screenshot_path)
        logger.info(f"截图成功，保存路径：{screenshot_path}")
        return screenshot_path
    except Exception as e:
        logger.error(f"截图失败，用例名称：{case_name}，错误信息：{str(e)}")
        return None