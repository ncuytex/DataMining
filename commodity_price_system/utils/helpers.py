"""
通用工具模块
提供时间处理、格式转换等通用函数。
"""

import re
from datetime import datetime, timedelta
from typing import List, Optional


def today() -> str:
    """返回今天的日期字符串 YYYY-MM-DD。"""
    return datetime.now().strftime("%Y-%m-%d")


def date_range(start: str, end: str) -> List[str]:
    """
    生成日期范围列表。

    参数：
        start: 起始日期 "YYYY-MM-DD"
        end: 结束日期 "YYYY-MM-DD"

    返回：
        日期字符串列表 ["YYYY-MM-DD", ...]
    """
    start_dt = datetime.strptime(start, "%Y-%m-%d")
    end_dt = datetime.strptime(end, "%Y-%m-%d")
    days = []
    current = start_dt
    while current <= end_dt:
        days.append(current.strftime("%Y-%m-%d"))
        current += timedelta(days=1)
    return days


def safe_float(value, default: float = 0.0) -> float:
    """
    安全将值转为 float，转换失败返回默认值。

    参数：
        value: 输入值
        default: 转换失败的默认值

    返回：
        float 类型数值
    """
    if value is None:
        return default
    if isinstance(value, (int, float)):
        return float(value)
    try:
        # 去除数字中的逗号、百分号等
        cleaned = re.sub(r"[^\d.\-]", "", str(value).strip())
        return float(cleaned) if cleaned else default
    except (ValueError, TypeError):
        return default


def safe_int(value, default: int = 0) -> int:
    """
    安全将值转为 int，转换失败返回默认值。

    参数：
        value: 输入值
        default: 转换失败的默认值

    返回：
        int 类型数值
    """
    if value is None:
        return default
    if isinstance(value, (int, float)):
        return int(value)
    try:
        cleaned = re.sub(r"[^\d.\-]", "", str(value).strip())
        return int(float(cleaned)) if cleaned else default
    except (ValueError, TypeError):
        return default
