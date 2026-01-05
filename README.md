# 豆瓣电影Top250爬虫

一个用于爬取豆瓣电影Top250页面数据的Python爬虫项目。

## 项目功能

本项目可以自动爬取豆瓣电影Top250页面（https://movie.douban.com/top250）的全部250部电影信息，包括：

- 排名
- 电影名称
- 年份
- 国家或地区
- 类型
- 导演
- 主演
- 评分
- 评价人数
- 简要介绍（如果有）

数据可以保存为CSV格式、JSON格式，或同时保存两种格式。

## 技术栈

- **Python**: 3.11+
- **依赖管理**: uv
- **HTTP请求**: requests
- **HTML解析**: BeautifulSoup4
- **数据结构**: dataclass

## 项目结构

```
movie_top250/
├── pyproject.toml          # 项目配置和依赖管理
├── README.md               # 项目说明文档
└── src/
    └── movie_top250/
        ├── __init__.py     # 包初始化文件
        ├── main.py         # 程序入口
        ├── crawler.py      # 爬虫逻辑（HTTP请求）
        ├── parser.py       # HTML解析逻辑
        ├── models.py       # 数据结构定义
        ├── storage.py      # 数据保存（CSV/JSON）
        ├── constants.py    # 常量（URL, Headers等）
        └── utils.py        # 通用工具函数
```

## 安装依赖

### 前置要求

1. 确保已安装 Python 3.11 或更高版本
2. 安装 uv 包管理工具（如果尚未安装）：

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

或使用 pip 安装：

```bash
pip install uv
```

### 安装项目依赖

使用 uv 安装项目依赖：

```bash
uv sync
```

## 使用方法

### 基本用法

在项目根目录下运行：

```bash
uv run python -m movie_top250.main
```

这将爬取所有250部电影，并在当前目录下生成 `douban_top250.csv` 和 `douban_top250.json` 文件。

### 命令行参数

支持以下命令行参数：

- `-o, --output`: 指定输出目录（默认：当前目录）
- `-f, --format`: 指定输出格式，可选 `csv`、`json` 或 `both`（默认：both）

#### 示例1：指定输出目录

```bash
uv run python -m movie_top250.main -o ./output
```

#### 示例2：只保存为JSON格式

```bash
uv run python -m movie_top250.main -f json
```

#### 示例3：只保存为CSV格式

```bash
uv run python -m movie_top250.main -f csv
```

#### 示例4：指定输出目录和格式

```bash
uv run python -m movie_top250.main -o ./data -f json
```

### 查看帮助信息

```bash
uv run python -m movie_top250.main --help
```

## 输出文件说明

程序运行成功后，会在指定目录下生成以下文件：

### douban_top250.csv

CSV格式的电影数据文件，包含以下列：

| 列名 | 说明 | 示例 |
|------|------|------|
| rank | 排名 | 1 |
| title | 电影名称 | 肖申克的救赎 |
| year | 年份 | 1994 |
| region | 国家或地区 | 美国 |
| genres | 类型（多个类型用逗号分隔） | 犯罪, 剧情 |
| director | 导演 | 弗兰克·德拉邦特 Frank Darabont |
| actors | 主演（多人用逗号分隔） | 蒂姆·罗宾斯 Tim Robbins, 摩根·弗里曼 Morgan Freeman |
| rating | 评分 | 9.7 |
| votes | 评价人数 | 2386523 |
| quote | 简要介绍 | 希望让人自由。 |

### douban_top250.json

JSON格式的电影数据文件，是一个包含所有电影对象的数组。每部电影对象的结构与CSV文件的列对应：

```json
[
  {
    "rank": 1,
    "title": "肖申克的救赎",
    "year": 1994,
    "region": "美国",
    "genres": "犯罪, 剧情",
    "director": "弗兰克·德拉邦特 Frank Darabont",
    "actors": "蒂姆·罗宾斯 Tim Robbins, 摩根·弗里曼 Morgan Freeman",
    "rating": 9.7,
    "votes": 2386523,
    "quote": "希望让人自由。"
  },
  ...
]
```

## 项目特点

1. **模块化设计**: 代码结构清晰，职责划分明确，易于维护和扩展
2. **类型安全**: 使用 dataclass 和类型注解，提高代码可读性和可靠性
3. **异常处理**: 对网络请求和数据处理进行了完善的异常处理
4. **合规爬取**: 
   - 设置合理的 User-Agent，模拟浏览器访问
   - 每次请求之间添加延迟（默认2秒），避免高频请求
   - 不使用并发或异步请求
5. **灵活输出**: 支持CSV、JSON或同时输出两种格式
6. **命令行友好**: 提供命令行参数，方便自定义输出目录和格式

## 注意事项

1. **仅用于学习和技术研究目的**: 本项目仅供学习和研究使用，请勿用于商业用途
2. **遵守网站规则**: 请遵守豆瓣网站的robots.txt规则和服务条款
3. **网络环境**: 确保网络连接正常，能够访问豆瓣网站
4. **反爬机制**: 如果遇到频繁被拒绝访问的情况，可以适当增加请求延迟时间（在 `constants.py` 中修改 `REQUEST_DELAY`）

