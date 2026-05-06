# ！/usr/bin/env python
# -*- coding:utf-8-*-
# @Time     :  2026/4/8 16:05
# @Author   :  snow-sakura
# @File     :  数据库基础.py
# @Software :  PyCharm

# 1.你们一般什么时候用到数据库？
# 在软件开发和测试中，数据库主要用于以下场景：
# 数据持久化：存储用户信息、订单记录、日志等需要长期保存的数据。
# 数据查询与统计：通过 SQL 查询获取报表数据、业务指标（如销售额、用户活跃度）。  -- 埋点测试有过对比验证数据
# 数据校验：测试时验证前端操作是否正确写入数据库（如注册后检查用户表是否新增记录）。
# 数据初始化：测试前插入测试数据，测试后清理数据，保证环境干净。
# 业务逻辑依赖：某些业务（如支付、库存扣减）需通过数据库事务保证一致性。

# 2.数据库基本的 SQL 语句相关的问题？
# 基本 SQL 语句分为四类：
# 数据查询语言（DQL）：SELECT（查询数据，如 SELECT * FROM users WHERE id=1）。
# 数据操作语言（DML）：INSERT（插入数据）、UPDATE（更新数据）、DELETE（删除数据）。
# 数据定义语言（DDL）：CREATE（创建表/库）、ALTER（修改表结构）、DROP（删除表/库）。
# 数据控制语言（DCL）：GRANT（授权）、REVOKE（回收权限）。

# 3.内连接和外连接有什么区别？
# 内连接（INNER JOIN）：只返回两个表中匹配的记录（即满足 ON 条件的行）。
# 示例：SELECT * FROM A INNER JOIN B ON A.id=B.a_id（仅返回 A 和 B 中 id 匹配的行）。
# 外连接：
# 左外连接（LEFT JOIN）：返回左表所有记录 + 右表匹配的记录（右表无匹配则用 NULL 填充）。
# 右外连接（RIGHT JOIN）：返回右表所有记录 + 左表匹配的记录（左表无匹配则用 NULL 填充）。
# 全外连接（FULL JOIN）：返回左右表所有记录（无匹配则用 NULL 填充，MySQL 不支持，需用 UNION 模拟）。

# 4.where 和 having 都是查询条件，有什么区别？
# WHERE：作用于原始数据行，在分组前过滤（不能用聚合函数，如 COUNT、SUM）。
# 示例：SELECT * FROM orders WHERE amount>100（过滤金额 >100 的订单）。
# HAVING：作用于分组后的结果，在分组后过滤（可以使用聚合函数）。必须有 group by 语句。
# 示例：SELECT user_id, COUNT(*) FROM orders GROUP BY user_id HAVING COUNT(*)>5（过滤订单数 >5 的用户）。

# 5. 查询的时候如何查询显示中间的 5 行数据？
# 不同数据库语法不同：
# MySQL：SELECT * FROM table LIMIT 5 OFFSET 5（从第 6 行开始，取 5 行）。
# Oracle：SELECT * FROM (SELECT t.*, ROWNUM rn FROM (SELECT * FROM table) t WHERE ROWNUM<=10) WHERE rn>5（第 6~10 行）。
# SQL Server：SELECT * FROM table ORDER BY id OFFSET 5 ROWS FETCH NEXT 5 ROWS ONLY（需先 ORDER BY）。

# 6. Oracle 客户端如何连接服务器？
# 步骤如下：
# 安装 Oracle 客户端（如 Oracle Instant Client）。
# 配置网络服务名：编辑 tnsnames.ora 文件，添加服务器信息：
"""
ORCL =
  (DESCRIPTION =
    (ADDRESS = (PROTOCOL = TCP)(HOST = 服务器IP)(PORT = 1521))
    (CONNECT_DATA =
      (SERVER = DEDICATED)
      (SERVICE_NAME = 服务名)
    )
  )
"""
# 使用工具连接：
# 命令行：sqlplus 用户名/密码@ORCL。
# 图形化工具（如 PL/SQL Developer）：输入用户名、密码、数据库（ORCL）。

# 7. 数据库测试的内容包含哪些？
# 数据库测试主要验证：
# 数据完整性：主键、外键、唯一约束、非空约束是否生效（如插入重复主键是否报错）。
# 数据准确性：业务操作后，数据库数据是否与预期一致（如转账后账户余额是否正确）。
# 存储过程/函数：逻辑是否正确，返回值是否符合预期。
# 性能测试：SQL查询效率、索引使用情况、事务并发处理能力。
# 安全性：权限控制（如普通用户是否能访问敏感表）、SQL 注入防护。

# 8.经典编写 SQL 实战面试题（一）：学生表、课程表、成绩表
# 假设表结构：
# 学生表 student(s_id, s_name)
# 课程表 course(c_id, c_name)
# 成绩表 score(s_id, c_id, score)
# 常见题目：
# """
#         # 查询“10001”课程比“10002”课程成绩高的学生信息：
#         SELECT * FROM student; # 先查询所有学生
#         SELECT * FROM course; # 再查询所有课程
#         SELECT * from score; # 再查询所有成绩
#
#         SELECT
#             s.*
#         FROM
#             student s
#             JOIN score sc1 ON s.s_id = sc1.s_id
#             AND sc1.c_id = '10001'
#             JOIN score sc2 ON s.s_id = sc2.s_id
#             AND sc2.c_id = '10002'
#         WHERE
#             sc1.score > sc2.score;
#         # 查询平均成绩大于 60 分的学生姓名：
#         SELECT
#             s.s_name
#         FROM
#             student s
#             JOIN score sc ON s.s_id = sc.s_id
#         GROUP BY
#             s.s_id
#         HAVING
#             AVG(sc.score) > 60;
# """

# 9.经典编写 SQL 实战面试题（二）：员工表、部门表、员工考核表
# 假设表结构：
# 员工表 emp(e_id, e_name, dept_id)
# 部门表 dept(dept_id, dept_name)
# 考核表 eval(e_id, score)
# 查询每个部门的员工数：
# SELECT d.dept_name,COUNT(e.e_id) AS 员工人数 FROM dept d INNER JOIN emp e ON d.dept_id=e.dept_id GROUP BY d.dept_id;
#
# 查询考核成绩最高的员工姓名： max limit 1 order by score desc limit 1
# SELECT e.e_name FROM emp e INNER JOIN eval s ON e.e_id = s.e_id ORDER BY s.score DESC LIMIT 1

# 10.什么是三范式？
# 三范式是数据库设计的规范，用于减少数据冗余：
# 第一范式（1NF）：字段不可再分（如“地址”拆分为省、市、区）。
# 第二范式（2NF）：在 1NF 基础上，非主键字段完全依赖主键（消除部分依赖，如订单明细表中，商品名称 应依赖 商品ID，而非订单ID）。
# 第三范式（3NF）：在 2NF 基础上，非主键字段不依赖其他非主键字段（消除传递依赖，如员工表中，“部门经理”应通过部门ID关联部门表，而非直接存储）。

# 11.什么是数据库索引？
# 索引是帮助数据库高效查询的数据结构（如 B+树、哈希），类似书籍目录，可加快数据检索速度。
# 优点：提高查询效率（尤其是大表）。
# 缺点：占用存储空间，降低插入/更新/删除速度（需维护索引）。
# 类型：主键索引（唯一+非空）、唯一索引、普通索引、全文索引（MySQL）。

# 12. 数据库怎么优化 SQL 查询效率？
# 索引优化：为常用查询条件（如 WHERE、JOIN）字段建索引，避免全表扫描。
# SQL 语句优化：
# 避免 SELECT *，只查询必要字段。
# 减少子查询，用 JOIN 代替。
# 避免在 WHERE 中对字段进行函数操作（如 WHERE YEAR(create_time)=2024）。
# 表结构优化：拆分大表（垂直/水平分表）、使用合适的数据类型（如用 INT 代替 VARCHAR 存数字）。
# 数据库配置：调整缓存大小（如 MySQL 的 innodb_buffer_pool_size）、开启查询缓存。

# 13.SQL 注入是如何产生的，如何防止？
# 产生原因：用户输入的参数未过滤，直接拼接 SQL 语句，导致恶意 SQL 被执行（如输入 ' OR '1'='1 绕过登录验证）。
# 防止方法：
# 使用预编译语句（如 Java 的 PreparedStatement、Python 的 pymysql 参数化查询）。
# 输入过滤：对用户输入的特殊字符（如 '、--）进行转义。
# 最小权限原则：数据库用户仅授予必要权限（如查询用户不授予 DROP 权限）。

# 14.如何一次性在数据库中插入 10000 条数据？
# 批量插入：使用 INSERT INTO table (col1, col2) VALUES (v1, v2), (v3, v4), ...（一次插入多行）。
# 脚本生成：用 Python/Shell 脚本生成 SQL 文件，再导入数据库（如 mysql -u用户 -p 库 < data.sql）。
# 数据库工具：MySQL 的 LOAD DATA INFILE、Oracle 的 SQL*Loader，适合导入大量文本数据。
# 事务优化：将插入操作放在一个事务中，减少事务提交次数（如每 1000 条提交一次）。

# ... existing code ...
# import time
# import pymysql
#
#
# def batch_insert_mysql():
#     # 1. 连接本地 MySQL 数据库
#     conn = pymysql.connect(
#         host="localhost",
#         port=3306,
#         user="root",
#         password="Wxh123456",  # 请替换为你的实际密码
#         database="student_management",  # 请确保数据库已存在
#         charset="utf8mb4"
#     )
#     cursor = conn.cursor()
#
#     try:
#         # 2. 创建表（如果不存在）
#         cursor.execute("""
#                        CREATE TABLE IF NOT EXISTS user
#                        (
#                            id
#                            INT
#                            PRIMARY
#                            KEY,
#                            name
#                            VARCHAR
#                        (
#                            50
#                        ),
#                            age INT
#                            )
#                        """)
#
#         # 3. 准备 10000 条数据
#         data = [(i, f"user_{i}", 20 + (i % 10)) for i in range(1, 10001)]
#
#         # 4. 批量插入
#         start_time = time.time()
#         sql = "INSERT INTO user (id, name, age) VALUES (%s, %s, %s)"
#         cursor.executemany(sql, data)
#         conn.commit()  # 统一提交事务
#         print(f"成功插入 10000 条数据，耗时：{time.time() - start_time:.4f} 秒")
#
#     except Exception as e:
#         print(f"插入失败：{e}")
#         conn.rollback()
#     finally:
#         cursor.close()
#         conn.close()
#
# batch_insert_mysql()
# ... existing code ...

# 15.Oracle、SQL Server、MySQL 之间有什么差异？
# 开源性：MySQL 开源（社区版免费），Oracle、SQL Server 商业闭源（需付费）。
# SQL 语法：
# 分页：MySQL 用 LIMIT，Oracle 用 ROWNUM，SQL Server 用 OFFSET FETCH。
# 字符串拼接：MySQL 用 CONCAT()，Oracle 用 ||，SQL Server 用 +。
# 存储引擎：MySQL 支持 InnoDB（事务）、MyISAM（非事务）；Oracle 仅支持自家引擎；SQL Server 用 In-Memory OLTP。
# 适用场景：MySQL 适合中小型 Web 应用；Oracle 适合大型企业级系统（如银行）；SQL Server 适合微软技术栈（.NET）项目。

# 16.你们在测试过程中什么时候用到数据库？
# 测试数据准备：插入测试用户、订单、商品等数据，模拟真实场景。
# 数据校验：验证前端操作是否正确写入数据库（如注册后检查 user 表是否有新记录）。
# 接口测试：验证接口返回数据与数据库存储是否一致（如查询接口返回的用户信息与 user 表是否匹配）。
# 性能测试：通过数据库监控工具（如 MySQL 的 SHOW STATUS）分析 SQL 执行效率，定位瓶颈。
# 缺陷定位：当功能异常时，查询数据库日志或表数据，判断是前端、后端还是数据库问题。




































