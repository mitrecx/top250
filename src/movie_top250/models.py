"""
电影数据模型定义

使用 dataclass 定义电影数据结构，确保类型安全和代码可读性
"""

from dataclasses import dataclass, field
from typing import Optional


@dataclass
class Movie:
    """
    电影数据模型
    
    字段说明：
    - rank: 排名
    - title: 电影名称
    - year: 年份
    - region: 国家或地区
    - genres: 类型列表
    - director: 导演
    - actors: 主演列表
    - rating: 评分
    - votes: 评价人数
    - quote: 简要介绍(可选)
    """
    rank: int
    title: str
    year: int
    region: str
    genres: list[str] = field(default_factory=list)
    director: str = ""
    actors: list[str] = field(default_factory=list)
    rating: float = 0.0
    votes: int = 0
    quote: Optional[str] = None

    def to_dict(self) -> dict:
        """
        将 Movie 对象转换为字典
        
        Returns:
            dict: 包含所有电影信息的字典
        """
        return {
            "rank": self.rank,
            "title": self.title,
            "year": self.year,
            "region": self.region,
            "genres": ", ".join(self.genres),
            "director": self.director,
            "actors": ", ".join(self.actors),
            "rating": self.rating,
            "votes": self.votes,
            "quote": self.quote or ""
        }
