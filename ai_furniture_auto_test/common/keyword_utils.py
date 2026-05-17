from common.log_utils import logger

def check_keyword_match(generated_keywords, expected_keywords, match_threshold=0.6):
    if not generated_keywords or not expected_keywords:
        logger.warning("生成关键词或预期关键词为空，匹配失败")
        return False

    match_count = 0
    for expected_keyword in expected_keywords:
        if expected_keyword in generated_keywords:
            match_count += 1

    match_rate = match_count / len(expected_keywords)
    logger.info(f"关键词匹配率：{match_rate:.2f}（阈值：{match_threshold}）")
    logger.info(f"生成关键词：{generated_keywords}，预期关键词：{expected_keywords}")

    return match_rate >= match_threshold