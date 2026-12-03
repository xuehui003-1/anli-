#!/usr/bin/env python3
"""绘制年终总结配图。需要 Pillow 和中文字体；可设置 CJK_FONT 指定字体文件。"""
import os
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

FONT = os.environ.get('CJK_FONT', '/tmp/cjkfont/NotoSansCJKsc-Regular.otf')
OUTPUT = Path(__file__).with_name('校企协同育人实践示意图.png')
img = Image.new('RGB', (2400, 1350), '#f7f9fc')
d = ImageDraw.Draw(img)

def font(size):
    return ImageFont.truetype(FONT, size)

def center(s, x, y, size, color):
    d.text((x, y), s, font=font(size), fill=color, anchor='mm')

def left(s, x, y, size, color):
    d.text((x, y), s, font=font(size), fill=color, anchor='lm')

# Clean, wide format for a department report or slide.
d.rectangle((0, 0, 2400, 20), fill='#1d527e')
left('校企协同育人实践', 105, 103, 65, '#173e61')
left('AI财税知识库：从企业真实需求到专业教学资源', 108, 181, 38, '#60778a')
d.rounded_rectangle((1915, 75, 2290, 155), radius=20, fill='#e4eef6')
center('2026年度案例', 2102, 114, 35, '#275d85')
d.line((105, 242, 2295, 242), fill='#d7e3ec', width=3)

cards = [
    ('01', '教师驻企', '42', '天', '走访企业业务岗位', '梳理政策查询与合规需求', '#27608d'),
    ('02', '共建知识库', '651', '篇', '归集政策文件', '设计分类与三要素检索', '#287681'),
    ('03', '业务服务与测试', '6', '组', '形成合规分析', '两轮19题测试及复测对比', '#73613c'),
    ('04', '毕设与课程转化', '3', '名', '学生承接毕业设计课题', '企业拟参与验收，成果回流', '#585f8d'),
]
start = 105
width = 510
gap = 50
y1, y2 = 305, 916
for i, (num, title, metric, unit, line1, line2, color) in enumerate(cards):
    x = start + i * (width + gap)
    d.rounded_rectangle((x, y1, x+width, y2), radius=24, fill='white', outline='#d7e2ea', width=3)
    d.rounded_rectangle((x, y1, x+width, y1+103), radius=24, fill=color)
    d.rectangle((x, y1+78, x+width, y1+103), fill=color)
    left(num, x+27, y1+52, 31, '#dbe9f1')
    center(title, x+width//2+20, y1+52, 41, 'white')
    center(metric, x+width//2-18, y1+217, 94, color)
    left(unit, x+width//2+72, y1+238, 38, color)
    d.line((x+45, y1+300, x+width-45, y1+300), fill='#e0e8ee', width=3)
    center(line1, x+width//2, y1+368, 34, '#314d60')
    center(line2, x+width//2, y1+433, 32, '#526c7d')
    if i < 3:
        mid = x+width+gap//2
        d.line((x+width+7, y1+300, x+width+gap-14, y1+300), fill='#87a7b7', width=5)
        d.polygon([(x+width+gap-6,y1+300),(x+width+gap-19,y1+291),(x+width+gap-19,y1+309)],fill='#87a7b7')

# Path is labelled explicitly as a goal, so planned activities are not presented as completed.
d.rounded_rectangle((105, 970, 2295, 1125), radius=22, fill='#e8f2ef', outline='#bfd8cf', width=3)
left('协同育人路径', 150, 1046, 41, '#316c60')
d.line((470, 1003, 470, 1093), fill='#b7d3c7', width=3)
center('教师下企业  →  企业出真题  →  学生做项目  →  成果回企业', 1390, 1044, 39, '#315f57')
center('注：企业参与验收及成果回流为后续推进环节；图中数据据现有案例材料整理。', 1200, 1220, 31, '#758b98')
img.save(OUTPUT, optimize=True, dpi=(300, 300))
print(OUTPUT)
