"""
常量定义

包含项目中的各种常量，如URL、Headers、分页参数等
"""

# 基础URL
BASE_URL = "https://movie.douban.com/top250"

# 每页显示的电影数量
ITEMS_PER_PAGE = 25

# 总页数 (Top250共250部电影，每页25条，共10页)
TOTAL_PAGES = 10

# HTTP请求头，模拟浏览器访问
HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Safari/537.36"
    ),
    "Accept": (
        "text/html,application/xhtml+xml,application/xml;q=0.9,"
        "image/webp,image/apng,*/*;q=0.8"
    ),
    "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8",
    "Connection": "keep-alive",
    "Upgrade-Insecure-Requests": "1",
}

# 请求超时时间（秒）
REQUEST_TIMEOUT = 10

# 请求间隔时间（秒），避免高频请求被封禁
REQUEST_DELAY = 2

# 输出文件名
OUTPUT_CSV = "douban_top250.csv"
OUTPUT_JSON = "douban_top250.json"

# CSS选择器说明：
# 这些选择器是根据豆瓣Top250页面的HTML结构确定的
# 
# 1. 电影列表项
#    selector: "div.info"
#    说明: 每部电影的信息都在 div.info 标签中
#
# 2. 排名
#    selector: "div.pic em"
#    说明: 排名在 div.pic 的 em 标签中，如 "1", "2" 等
#
# 3. 电影标题
#    selector: "div.hd a span.title"
#    说明: 标题在 div.hd 下的 a 标签内的 span.title 中
#
# 4. 电影信息（年份、地区、类型）
#    selector: "div.bd p:nth-of-type(1)"
#    说明: 信息在 div.bd 下的第一个 p 标签中，格式如：
#          "导演: 弗兰克·德拉邦特 Frank Darabont&nbsp;&nbsp;&nbsp;主演: 蒂姆·罗宾斯 Tim Robbins /...
#           1994&nbsp;/&nbsp;美国&nbsp;/&nbsp;犯罪 剧情"
#
# 5. 评分
#    selector: "div.bd div.star span.rating_num"
#    说明: 评分在 div.star 下的 span.rating_num 中，如 "9.7"
#
# 6. 评价人数
#    selector: "div.bd div.star span:last-child"
#    说明: 评价人数在 div.star 下的最后一个 span 中，如 "2386523人评价"
#
# 7. 简要介绍
#    selector: "div.bd p.quote span.inq"
#    说明: 如果有简介，会在 p.quote 的 span.inq 中
