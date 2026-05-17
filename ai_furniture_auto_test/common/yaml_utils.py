import yaml
import os
from common.log_utils import logger

def read_yaml(file_path):
    abs_path = os.path.abspath(file_path)
    try:
        with open(abs_path, "r", encoding="utf-8") as f:
            data = yaml.safe_load(f)
        logger.info(f"成功读取yaml文件：{abs_path}")
        return data
    except Exception as e:
        logger.error(f"读取yaml文件失败：{abs_path}，错误信息={str(e)}")
        raise

def write_yaml(file_path, data):
    abs_path = os.path.abspath(file_path)
    try:
        with open(abs_path, "w", encoding="utf-8") as f:
            yaml.dump(data, f, allow_unicode=True, sort_keys=False)
        logger.info(f"成功写入yaml文件：{abs_path}")
    except Exception as e:
        logger.error(f"写入yaml文件失败：{abs_path}，错误信息={str(e)}")
        raise