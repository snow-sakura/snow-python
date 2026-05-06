# ！/usr/bin/env python
# -*- coding:utf-8-*-
# @Time     :  2026/4/16 13:18
# @Author   :  snow-sakura
# @File     :  软件测试-性能测试.py
# @Software :  PyCharm
# 1.性能测试中，TPS、响应时间和并发用户数之间的关系是什么？
# TPS：Transaction Per Second，即事务每秒数。TPS表示每秒处理事务的数量。
# 响应时间：表示从用户发出请求到接收到响应的时间。
# 并发用户数：并发用户数是指在测试过程中，有多少用户同时访问测试系统。
# TPS、响应时间和并发用户数之间关系如下：
#
# 1.TPS和并发用户数成正比关系：当并发用户数增加时，TPS也会增加。这是因为当并发用户数增加时，测试系统会处理更多的事务，从而提高TPS。
# 2.TPS和响应时间成正比关系：当响应时间增加时，TPS也会减少。这是因为当响应时间增加时，测试系统会处理更少的事务，从而减少TPS。
# 3.TPS和响应时间成正比关系：当TPS增加时，响应时间也会增加。这是因为当TPS增加时，测试系统会处理更多的事务
# 公式参考：TPS = 并发数 / 平均响应时间。

# 2.使用 JMeter 进行性能测试时，如何模拟 100 个用户同时点击“登录”按钮？
# 使用JMeter进行性能测试时，可以通过设置线程组（Thread Group）的属性来模拟100个用户同时点击“登录”按钮。以下是设置步骤：
# 1.在JMeter中创建一个新的测试计划。
# 2.在测试计划中添加一个新的线程组（Thread Group）。
# 3.在Thread Group中设置线程数（Threads）为100。
# 4.在Thread Group中添加一个新的HTTP请求（HTTP Request）。
# 5.在HTTP请求中设置请求URL为登录页面的URL。
# 6.在HTTP请求中设置请求方法为POST。
# 7.在HTTP请求中添加参数，参数名称为用户名，参数值为用户名。
# 8.在HTTP请求中添加参数，参数名称为密码，参数值为密码。
# 9.在HTTP请求中添加一个HTTP Cookie Manager。
# 10.在HTTP请求中添加一个HTTP Header Manager。
# 11.在HTTP请求中添加一个HTTP Post Body Data。
# 12.在HTTP请求中添加一个HTTP Response Assertion。
# 13.在HTTP请求中添加一个HTTP Sampler Result Tree。
# 14.运行测试计划。

# 3.性能测试发现 CPU 占用率很高，你如何分析原因？
# 定位进程：使用 top 命令查看是哪个进程占用 CPU 高。
# 定位线程：使用 top -H -p <PID> 查看该进程下哪个线程占用高。
# 转换进制：将线程 ID 转换为 16 进制 (printf "%x\n" <TID>)。
# 堆栈分析：使用 jstack <PID> | grep <16进制TID> -A 20 查看该线程正在执行的代码堆栈。
# 常见原因：死循环、复杂的正则计算、频繁 GC（垃圾回收）、死锁等。