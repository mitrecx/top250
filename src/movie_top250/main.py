"""
程序入口

豆瓣电影Top250爬虫的主程序
"""

import argparse
import sys
from pathlib import Path

from .crawler import DoubanCrawler
from .parser import DoubanParser
from .storage import DataStorage
from .constants import TOTAL_PAGES


def main():
    """
    主函数
    """
    # 解析命令行参数
    parser = argparse.ArgumentParser(
        description="豆瓣电影Top250爬虫 - 爬取豆瓣电影Top250页面数据"
    )
    parser.add_argument(
        "-o", "--output",
        type=str,
        default=".",
        help="输出目录（默认：当前目录）"
    )
    parser.add_argument(
        "-f", "--format",
        choices=["csv", "json", "both"],
        default="both",
        help="输出格式：csv, json 或 both（默认：both）"
    )
    
    args = parser.parse_args()
    
    print("=" * 60)
    print("豆瓣电影Top250爬虫")
    print("=" * 60)
    print()
    
    # 初始化各个模块
    crawler = DoubanCrawler()
    parser_obj = DoubanParser()
    storage = DataStorage(output_dir=args.output)
    
    # 步骤1: 抓取所有页面
    print(f"开始抓取 {TOTAL_PAGES} 页数据...")
    print("-" * 60)
    html_pages = crawler.fetch_all_pages()
    print()
    
    if not html_pages:
        print("错误：未能获取任何页面数据")
        sys.exit(1)
    
    print(f"成功获取 {len(html_pages)} 页数据")
    print()
    
    # 步骤2: 解析页面数据
    print("开始解析页面数据...")
    print("-" * 60)
    movies = parser_obj.parse_all_pages(html_pages)
    print()
    
    if not movies:
        print("错误：未能解析出任何电影数据")
        sys.exit(1)
    
    print(f"成功解析 {len(movies)} 部电影")
    print()
    
    # 显示前3部电影作为示例
    print("前3部电影信息:")
    print("-" * 60)
    for i, movie in enumerate(movies[:3], 1):
        print(f"{i}. {movie.title} ({movie.year}) - 评分: {movie.rating}")
    print()
    
    # 步骤3: 保存数据
    print("开始保存数据...")
    print("-" * 60)
    success = storage.save(movies, format=args.format)
    print()
    
    if success:
        print("=" * 60)
        print("爬取完成！")
        print("=" * 60)
        print(f"总计爬取: {len(movies)} 部电影")
        print(f"输出格式: {args.format}")
        print(f"输出目录: {Path(args.output).absolute()}")
        print()
    else:
        print("错误：数据保存失败")
        sys.exit(1)


if __name__ == "__main__":
    main()
