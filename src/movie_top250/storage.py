"""
数据存储模块

负责将电影数据保存为CSV或JSON格式
"""

import csv
import json
from pathlib import Path
from typing import Literal

from .constants import OUTPUT_CSV, OUTPUT_JSON
from .models import Movie


class DataStorage:
    """
    数据存储类
    
    负责将电影数据保存到文件
    """
    
    def __init__(self, output_dir: str = "."):
        """
        初始化存储器
        
        Args:
            output_dir: 输出目录路径
        """
        self.output_dir = Path(output_dir)
        # 确保输出目录存在
        self.output_dir.mkdir(parents=True, exist_ok=True)
    
    def save_to_csv(self, movies: list[Movie], filename: str = OUTPUT_CSV) -> bool:
        """
        将电影数据保存为CSV文件
        
        Args:
            movies: 电影对象列表
            filename: 输出文件名
            
        Returns:
            是否保存成功
        """
        if not movies:
            print("没有电影数据可保存")
            return False
        
        filepath = self.output_dir / filename
        
        try:
            with open(filepath, "w", newline="", encoding="utf-8-sig") as f:
                # 定义CSV表头
                fieldnames = [
                    "rank",
                    "title",
                    "year",
                    "region",
                    "genres",
                    "director",
                    "actors",
                    "rating",
                    "votes",
                    "quote"
                ]
                
                writer = csv.DictWriter(f, fieldnames=fieldnames)
                writer.writeheader()
                
                # 写入电影数据
                for movie in movies:
                    writer.writerow(movie.to_dict())
            
            print(f"CSV文件已保存: {filepath.absolute()}")
            print(f"共保存 {len(movies)} 部电影")
            return True
            
        except Exception as e:
            print(f"保存CSV文件失败: {e}")
            return False
    
    def save_to_json(self, movies: list[Movie], filename: str = OUTPUT_JSON, 
                     indent: int = 2, ensure_ascii: bool = False) -> bool:
        """
        将电影数据保存为JSON文件
        
        Args:
            movies: 电影对象列表
            filename: 输出文件名
            indent: JSON缩进空格数
            ensure_ascii: 是否确保ASCII编码（False支持中文）
            
        Returns:
            是否保存成功
        """
        if not movies:
            print("没有电影数据可保存")
            return False
        
        filepath = self.output_dir / filename
        
        try:
            # 将Movie对象列表转换为字典列表
            data = [movie.to_dict() for movie in movies]
            
            with open(filepath, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=indent, ensure_ascii=ensure_ascii)
            
            print(f"JSON文件已保存: {filepath.absolute()}")
            print(f"共保存 {len(movies)} 部电影")
            return True
            
        except Exception as e:
            print(f"保存JSON文件失败: {e}")
            return False
    
    def save(self, movies: list[Movie], 
             format: Literal["csv", "json", "both"] = "both") -> bool:
        """
        保存电影数据，支持多种格式
        
        Args:
            movies: 电影对象列表
            format: 保存格式，可选 "csv", "json", "both"
            
        Returns:
            是否至少有一种格式保存成功
        """
        if not movies:
            print("没有电影数据可保存")
            return False
        
        success = False
        
        if format in ("csv", "both"):
            if self.save_to_csv(movies):
                success = True
        
        if format in ("json", "both"):
            if self.save_to_json(movies):
                success = True
        
        return success
