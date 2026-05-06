# ！/usr/bin/env python
# -*- coding:utf-8-*-
# @Time     :  2026/4/16 12:48
# @Author   :  snow-sakura
# @File     :  软件测试-代码和数据库.py
# @Software :  PyCharm

# 1.(Python/Java) 请手写代码：统计一个字符串中每个字符出现的次数。
# 定义一个随机的字符串 a = "adgai324afs,hello,python"
# 使用字符串的内置函数和方法count(),循环遍历 for
# a = "adgai324afs,hello,python"
# for i in a:
#     print(i,a.count(i))

# def count_chars(s):
#     char_dict = {}
#     for char in s:
#         if char in char_dict:
#             char_dict[char] += 1
#         else:
#             char_dict[char] = 1
#     return char_dict
#
# # 测试
# print(count_chars("adgai324afs,hello,python"))
# # 输出: {'h': 1, 'e': 1, 'l': 3, 'o': 2, ' ': 1, 'w': 1, 'r': 1, 'd': 1}

# 2.(SQL) 有一张学生表 Student (Id, Name, Score)，请查询分数大于 80 分的学生姓名，并按分数降序排列。
# SELECT Name FROM Student WHERE Score > 80 ORDER BY Score DESC;

# 3.(Python) 请手写代码：判断一个数是否是素数。
# 输入：num = 17
# 输出：True
# def is_prime(num):
#     if num < 2:
#         return False
#     for i in range(2, int(num**0.5) + 1):
#         if num % i == 0:
#             return False
#     return True
# print(is_prime(17))

# 4.Student-Sourse-SC-Teacher表关系如下：
# Student（sid，Sname，Sage，Ssex）学生表
# Course（cid，Cname，tid）课程表
# SC（sid，cid，score）成绩表
# Teacher（tid，Tname）教师表写出sql语句：
    # 1.查询课程"001"课程比"002"课程成绩高的所有学生的学号
    # SELECT sid FROM SC WHERE cid = '001' AND score > (SELECT score FROM SC WHERE cid = '002');
    # 2.修改学号为20131201的语文成绩为100
    # UPDATE SC SET score = 100 WHERE sid = '20131201' AND cid = '001';
    # 3. 插入一条名为“李四”的教师记录
    # INSERT INTO Teacher VALUES ('T04', '李四');
    # 4. 删除学习“叶平”老师课程的 sc 表记录
    # DELETE FROM SC WHERE cid IN (SELECT cid FROM Course WHERE tid = 'T02');

# 5. 员工信息 A-员工亲属信息表 B 表关系如下：
# 员工信息表 A：员工标号（codecode，PK），员工姓名（codename），员工性别（codesex），联系电话（codetel），备注（remarks）
# 员工亲属信息表 B：员工编码（codecode），亲属编码（recodecode，PK），亲属姓名（recodename），联系电话（recodetel），备注（remarks）
# 写出 sql 语句：
    # 1. 向员工信息表中插入一条数据：（001，张三，男，010-62570007，北京市海淀区）
    # INSERT INTO A VALUES ('001', '张三', '男', '010-62570007', '北京市海淀区');
    # 2. 查询出亲属数量大于 1 的员工编码，员工姓名，员工亲属数量有部分员工亲属信息重复录入（亲属编码不同，其他相同），出现这种情况的员工编码，重复的亲属编码，亲属姓名查询出来。
    # SELECT A.codecode, A.codename, COUNT(B.recodecode) AS "亲属数量" FROM A LEFT JOIN B ON A.codecode = B.codecode GROUP BY A.codecode HAVING COUNT(B.recodecode) > 1;

# 6. 部门表 dept-雇员表 emp 表关系如下：
# 部门表 dept：部门标号（DEPTNO），部门名称（DNAME），所在位置（LOC）
# 雇员表 emp：员工标号（Empno），员工名称（Emname），员工工位（Job），经理（Mgr），雇佣日期（Hiredate），薪水（Sal），部门编号（Deptno）
# 写出 sql 语句：
    # 1. 找出部门名称为 ACCOUNTING 的部门下的所有员工名称？
    # SELECT Ename FROM emp WHERE Deptno = (SELECT DEPTNO FROM dept WHERE Dname = 'ACCOUNTING');
    # 2. 找出部门名称为 SALES 的部门下每月需要发出的薪水总额？
    # SELECT SUM(Sal) FROM emp WHERE Deptno = (SELECT DEPTNO FROM dept WHERE Dname = 'SALES');
    # 3. 找出部门名称为 SALES 的部门的部门经理？
    # SELECT Ename FROM emp WHERE Mgr = (SELECT Mgr FROM emp WHERE Deptno = (SELECT DEPTNO FROM dept WHERE Dname = 'SALES'));
    # 4. 找出部门名称为 RESEARCH 的部门下雇佣日期为 1980-12-17 的员工？
    # SELECT Ename FROM emp WHERE Deptno = (SELECT DEPTNO FROM dept WHERE Dname = 'RESEARCH') AND Hiredate = '1980-12-17';

# 7. Student-coures-Studentcourse 表关系如下：
# student(sno,sname,age,sdept) 学生表
# course(cno,cname,teacher) 课程表
# Studentcourse(sno,cno,grade)选课表
# 写出 sql 语句：
    # 1. 查询所有课程都及格的学生号和姓名
    # SELECT sno,sname FROM student WHERE sno IN (SELECT sno FROM Studentcourse WHERE grade >= 60);
    # 2. 查询平均分不及格的课程号和平均成绩
    # SELECT cno,AVG(grade) AS "平均成绩" FROM Studentcourse GROUP BY cno HAVING AVG(grade) < 60;
    # 3. 找出各门课程的平均成绩，输出课程号和平均成绩
    # SELECT cno,AVG(grade) AS "平均成绩" FROM Studentcourse GROUP BY cno;
    # 4. 找出没有选择 c2 课程的学生信息
    # SELECT * FROM student WHERE sno NOT IN (SELECT sno FROM Studentcourse WHERE cno = 'c2');

# 8.1. 用 SQL 查询购买过 goods_id 为 1001 的用户的 user_id
#   1. 用 SQL 语句查询出所有购买过 1001 这个商品的user_id
# SELECT user_id FROM orders WHERE goods_id = 1001;
#   2. 用 SQL 查询 2017 年 7 月 1 号后（含 7 月 1 号）购买过 1001 这个商品的user_id 和oeder_id, goods_id 和 price
# SELECT user_id, order_id, goods_id, price FROM orders WHERE goods_id = 1001 AND order_time >= '2017-07-01';
#   3. 用 SQL 查询出订单所含商品明细总金额〉=50 的 order_id 和 user_id
# SELECT order_id, user_id FROM orders WHERE order_id IN (SELECT order_id FROM order_detail WHERE amount * price >= 50);











