# ！/usr/bin/env python
# -*- coding:utf-8-*-
# @Time     :  2026/4/16 12:57
# @Author   :  snow-sakura
# @File     :  软件测试-Linux.py
# @Software :  PyCharm

# 1.(Linux) 如何查看日志文件中包含 "ERROR" 关键字的后 10 行内容？
# tail -n 10 /var/log/messages | grep "ERROR"