"""
HTML解析模块

负责从豆瓣Top250页面中提取电影信息
"""

import re
from typing import Optional

from bs4 import BeautifulSoup, Tag

from .models import Movie
from .utils import (
    clean_text,
    extract_numbers,
    extract_director_actors,
    extract_year_region_genres,
)


class DoubanParser:
    """
    豆瓣HTML解析器
    
    负责从HTML中提取电影数据
    """
    
    def parse_page(self, html: str) -> list[Movie]:
        """
        解析单个页面，提取所有电影信息
        
        Args:
            html: 页面HTML内容
            
        Returns:
            电影对象列表
        """
        soup = BeautifulSoup(html, "html.parser")
        movies = []
        
        # 查找所有电影条目
        # 每部电影在 <div class="item"> 标签中
        movie_items = soup.find_all("div", class_="item")
        
        print(f"找到 {len(movie_items)} 部电影")
        
        for item in movie_items:
            movie = self.parse_movie_item(item)
            if movie:
                movies.append(movie)
        
        return movies
    
    def parse_movie_item(self, item: Tag) -> Optional[Movie]:
        """
        解析单个电影条目
        
        Args:
            item: 电影条目的BeautifulSoup Tag对象
            
        Returns:
            Movie对象，如果解析失败则返回 None
        """
        try:
            # 提取排名
            # CSS选择器: div.pic em
            rank_elem = item.select_one("div.pic em")
            rank = int(rank_elem.text.strip()) if rank_elem else 0
            
            # 提取标题
            # CSS选择器: div.hd a span.title
            # 可能有多个title（中文名和英文名），我们取第一个
            title_elem = item.select_one("div.hd a span.title")
            title = clean_text(title_elem.text) if title_elem else "未知"
            
            # 提取电影信息（导演、主演、年份、地区、类型）
            # CSS选择器: div.bd p
            info_elem = item.select_one("div.bd p")
            director = ""
            actors = []
            year = 0
            region = ""
            genres = []
            
            if info_elem:
                # 获取纯文本
                info_text = info_elem.get_text()
                
                # 提取导演和主演
                # 格式: 导演: XXX 主演: XXX
                director = ""
                actors = []
                
                # 使用正则提取导演
                director_match = re.search(r"导演[:：]\s*([^主演]+)", info_text)
                if director_match:
                    director = clean_text(director_match.group(1))
                
                # 提取主演
                actors_match = re.search(r"主演[:：]\s*(.+)", info_text)
                if actors_match:
                    actors_text = actors_match.group(1)
                    # 按斜杠分割主演
                    actors = [clean_text(actor) for actor in actors_text.split("/") if clean_text(actor)]
                
                # 提取年份、地区、类型
                # 格式: 年份 / 地区 / 类型1 类型2
                year = 0
                region = ""
                genres = []
                
                # 提取年份（4位数字）
                year_match = re.search(r"(\d{4})", info_text)
                if year_match:
                    year = int(year_match.group(1))
                
                # 提取地区和类型
                # 找到年份之后的内容
                year_pos = info_text.find(str(year))
                if year_pos != -1:
                    # 获取年份之后的所有文本
                    after_year = info_text[year_pos + 4:]
                    
                    # 按斜杠分割
                    parts = [part.strip() for part in after_year.split("/") if part.strip()]
                    
                    if len(parts) >= 1:
                        # 第一个部分是地区
                        region = parts[0]
                        
                        # 第二个部分开始是类型
                        if len(parts) >= 2:
                            genre_text = " ".join(parts[1:])
                            genres = [g.strip() for g in genre_text.split() if g.strip()]
            
            # 提取评分
            # CSS选择器: span.rating_num
            rating_elem = item.select_one("span.rating_num")
            rating = float(rating_elem.text.strip()) if rating_elem else 0.0
            
            # 提取评价人数
            # 评价人数在包含"人评价"文本的span中
            votes = 0
            for span in item.find_all("span"):
                text = span.get_text(strip=True)
                if "人评价" in text:
                    votes = extract_numbers(text)
                    break
            
            # 提取简要介绍
            # CSS选择器: p.quote span
            quote_elem = item.select_one("p.quote span")
            quote = clean_text(quote_elem.text) if quote_elem else None
            
            # 创建Movie对象
            movie = Movie(
                rank=rank,
                title=title,
                year=year,
                region=region,
                genres=genres,
                director=director,
                actors=actors,
                rating=rating,
                votes=votes,
                quote=quote
            )
            
            return movie
            
        except Exception as e:
            print(f"解析电影条目失败: {e}")
            return None
    
    def parse_all_pages(self, html_pages: list[str]) -> list[Movie]:
        """
        解析所有页面
        
        Args:
            html_pages: 页面HTML内容列表
            
        Returns:
            所有电影的列表
        """
        all_movies = []
        
        for i, html in enumerate(html_pages):
            print(f"\n正在解析第 {i + 1} 页...")
            movies = self.parse_page(html)
            all_movies.extend(movies)
        
        return all_movies
