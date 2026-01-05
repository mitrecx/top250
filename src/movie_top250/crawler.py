"""
爬虫模块

负责HTTP请求和页面抓取
"""

import time
from typing import Optional

import requests
from bs4 import BeautifulSoup

from .constants import (
    BASE_URL,
    HEADERS,
    ITEMS_PER_PAGE,
    REQUEST_TIMEOUT,
    REQUEST_DELAY,
)


class DoubanCrawler:
    """
    豆瓣爬虫类
    
    负责向豆瓣网站发送HTTP请求并获取页面内容
    """
    
    def __init__(self):
        """初始化爬虫"""
        self.session = requests.Session()
        self.session.headers.update(HEADERS)
    
    def get_page_url(self, start: int = 0) -> str:
        """
        构建分页URL
        
        Args:
            start: 起始位置（0, 25, 50, ...）
            
        Returns:
            完整的页面URL
        """
        return f"{BASE_URL}?start={start}"
    
    def fetch_page(self, url: str) -> Optional[str]:
        """
        获取指定URL的HTML内容
        
        Args:
            url: 要抓取的页面URL
            
        Returns:
            HTML文本内容，如果请求失败则返回 None
        """
        try:
            print(f"正在抓取: {url}")
            response = self.session.get(
                url,
                timeout=REQUEST_TIMEOUT
            )
            
            # 检查响应状态码
            if response.status_code != 200:
                print(f"请求失败，状态码: {response.status_code}")
                return None
            
            # 检查响应内容是否有效
            if not response.text or len(response.text) < 100:
                print("响应内容为空或过短")
                return None
            
            print(f"抓取成功，页面长度: {len(response.text)} 字符")
            return response.text
            
        except requests.exceptions.Timeout:
            print(f"请求超时: {url}")
            return None
        except requests.exceptions.ConnectionError:
            print(f"连接错误: {url}")
            return None
        except requests.exceptions.RequestException as e:
            print(f"请求异常: {e}")
            return None
    
    def fetch_page_with_delay(self, url: str, delay: float = REQUEST_DELAY) -> Optional[str]:
        """
        获取页面内容，并在请求后添加延迟
        
        Args:
            url: 要抓取的页面URL
            delay: 请求后的延迟时间（秒）
            
        Returns:
            HTML文本内容，如果请求失败则返回 None
        """
        html = self.fetch_page(url)
        
        # 请求后延迟，避免高频请求
        if html:
            if delay > 0:
                print(f"等待 {delay} 秒...")
                time.sleep(delay)
        
        return html
    
    def parse_html(self, html: str) -> Optional[BeautifulSoup]:
        """
        将HTML文本解析为BeautifulSoup对象
        
        Args:
            html: HTML文本
            
        Returns:
            BeautifulSoup对象，如果解析失败则返回 None
        """
        try:
            soup = BeautifulSoup(html, "html.parser")
            return soup
        except Exception as e:
            print(f"HTML解析失败: {e}")
            return None
    
    def fetch_all_pages(self) -> list[str]:
        """
        抓取所有页面的HTML内容
        
        Returns:
            包含所有页面HTML的列表
        """
        html_pages = []
        
        for page_num in range(10):  # 共10页
            start = page_num * ITEMS_PER_PAGE
            url = self.get_page_url(start)
            
            html = self.fetch_page_with_delay(url)
            
            if html:
                html_pages.append(html)
            else:
                print(f"第 {page_num + 1} 页抓取失败，跳过")
        
        return html_pages
