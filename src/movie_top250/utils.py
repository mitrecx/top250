"""
通用工具函数

提供项目中使用的辅助功能
"""

import re
import time
from typing import Optional


def clean_text(text: str) -> str:
    """
    清理文本，去除多余的空白字符
    
    Args:
        text: 原始文本
        
    Returns:
        清理后的文本
    """
    return re.sub(r"\s+", " ", text).strip()


def extract_numbers(text: str) -> Optional[int]:
    """
    从文本中提取数字
    
    Args:
        text: 包含数字的文本，如 "2386523人评价"
        
    Returns:
        提取的数字，如果未找到则返回 None
    """
    match = re.search(r"\d+", text)
    if match:
        return int(match.group())
    return None


def extract_director_actors(info_text: str) -> tuple[str, list[str]]:
    """
    从电影信息中提取导演和主演
    
    Args:
        info_text: 电影信息文本，如 "导演: 弗兰克·德拉邦特 Frank Darabont&nbsp;&nbsp;&nbsp;主演: 蒂姆·罗宾斯 Tim Robbins /..."
        
    Returns:
        (director, actors) 元组
    """
    # 清理HTML实体和空白
    text = info_text.replace("&nbsp;", " ").replace("/", " / ")
    
    # 提取导演
    director = ""
    director_match = re.search(r"导演[:：]\s*([^主演]+)", text)
    if director_match:
        director = clean_text(director_match.group(1))
    
    # 提取主演
    actors = []
    actors_match = re.search(r"主演[:：]\s*(.+?)(?=\d{4})", text)
    if actors_match:
        actors_text = actors_match.group(1)
        # 按斜杠分割主演
        actors = [clean_text(actor) for actor in actors_text.split("/") if clean_text(actor)]
    
    return director, actors


def extract_year_region_genres(info_text: str) -> tuple[int, str, list[str]]:
    """
    从电影信息中提取年份、地区和类型
    
    Args:
        info_text: 电影信息文本，如 "1994 / 美国 / 犯罪 剧情"
        
    Returns:
        (year, region, genres) 元组
    """
    # 清理HTML实体和空白
    text = info_text.replace("&nbsp;", " ")
    
    # 提取年份（4位数字）
    year = 0
    year_match = re.search(r"(\d{4})", text)
    if year_match:
        year = int(year_match.group(1))
    
    # 提取地区和类型
    # 格式通常是：年份 / 地区 / 类型1 类型2 ...
    parts = [part.strip() for part in text.split("/") if part.strip()]
    
    region = ""
    genres = []
    
    if len(parts) >= 2:
        # 第二个部分是地区
        region = parts[1]
        
        # 从第三部分开始是类型
        if len(parts) >= 3:
            # 合并剩余部分，按空格分割类型
            remaining_text = " ".join(parts[2:])
            genres = [genre.strip() for genre in remaining_text.split() if genre.strip()]
    
    return year, region, genres


def sleep_if_needed(delay: float = 2) -> None:
    """
    休眠指定秒数，避免高频请求
    
    Args:
        delay: 休眠时间（秒）
    """
    if delay > 0:
        time.sleep(delay)
