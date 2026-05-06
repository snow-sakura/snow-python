"""
SQL 注入演示 Demo
展示 SQL 注入攻击原理、测试方法和预防措施
"""

import sqlite3
import os


class SQLInjectionDemo:
    """SQL 注入演示类"""
    
    def __init__(self):
        self.db_path = "demo_users.db"
        self.init_database()
    
    def init_database(self):
        """初始化数据库，创建用户表并插入测试数据"""
        # 如果数据库已存在，先删除
        if os.path.exists(self.db_path):
            os.remove(self.db_path)
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # 创建用户表
        cursor.execute('''
            CREATE TABLE users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL,
                password TEXT NOT NULL,
                email TEXT
            )
        ''')
        
        # 插入测试数据
        test_users = [
            ('admin', 'admin123', 'admin@example.com'),
            ('user1', 'password1', 'user1@example.com'),
            ('user2', 'password2', 'user2@example.com'),
            ('test', 'test123', 'test@example.com'),
        ]
        
        cursor.executemany(
            'INSERT INTO users (username, password, email) VALUES (?, ?, ?)',
            test_users
        )
        
        conn.commit()
        conn.close()
        print("✓ 数据库初始化完成，已创建测试用户\n")
    
    def login_vulnerable(self, username, password):
        """
        【不安全】存在 SQL 注入漏洞的登录方法
        使用字符串拼接 SQL，容易被攻击
        """
        print(f"\n{'='*60}")
        print(f"【不安全的登录方式 - 存在 SQL 注入漏洞】")
        print(f"{'='*60}")
        print(f"输入用户名: {username}")
        print(f"输入密码: {password}")
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # ❌ 危险！直接拼接 SQL 语句
        sql = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"
        print(f"\n执行的 SQL 语句:\n{sql}\n")
        
        try:
            cursor.execute(sql)
            result = cursor.fetchone()
            
            if result:
                print(f"✗ 登录成功！用户信息: ID={result[0]}, 用户名={result[1]}, 邮箱={result[3]}")
                print("⚠️  警告：这种方式存在严重的 SQL 注入风险！")
            else:
                print("✗ 登录失败：用户名或密码错误")
        
        except Exception as e:
            print(f"✗ 数据库错误: {e}")
            print("⚠️  错误信息暴露了数据库结构，这也是安全问题！")
        
        finally:
            conn.close()
    
    def login_safe(self, username, password):
        """
        【安全】使用预编译语句防止 SQL 注入
        """
        print(f"\n{'='*60}")
        print(f"【安全的登录方式 - 使用预编译语句】")
        print(f"{'='*60}")
        print(f"输入用户名: {username}")
        print(f"输入密码: {password}")
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # ✓ 安全！使用参数化查询（预编译语句）
        sql = "SELECT * FROM users WHERE username=? AND password=?"
        print(f"\n执行的 SQL 语句:\n{sql}")
        print(f"参数: ('{username}', '{password}')\n")
        
        try:
            cursor.execute(sql, (username, password))
            result = cursor.fetchone()
            
            if result:
                print(f"✓ 登录成功！用户信息: ID={result[0]}, 用户名={result[1]}, 邮箱={result[3]}")
            else:
                print("✓ 登录失败：用户名或密码错误")
                print("✓ 即使输入恶意代码，也不会执行，因为使用了参数化查询")
        
        except Exception as e:
            print(f"✗ 数据库错误: {e}")
        
        finally:
            conn.close()
    
    def demonstrate_injection(self):
        """演示各种 SQL 注入攻击"""
        print("\n" + "="*60)
        print("SQL 注入攻击演示")
        print("="*60)
        
        # 测试用例 1: 正常登录
        print("\n【测试 1】正常登录")
        self.login_vulnerable('admin', 'admin123')
        
        # 测试用例 2: SQL 注入 - 绕过登录
        print("\n\n【测试 2】SQL 注入攻击 - 绕过登录验证")
        print("攻击 payload: admin' --")
        print("说明: -- 是 SQL 注释符号，后面的内容会被忽略")
        self.login_vulnerable("admin' --", "anything")
        
        # 测试用例 3: SQL 注入 - OR 条件永远为真
        print("\n\n【测试 3】SQL 注入攻击 - 利用 OR 条件")
        print("攻击 payload: ' OR '1'='1")
        print("说明: '1'='1' 永远为真，可以绕过密码验证")
        self.login_vulnerable("' OR '1'='1", "' OR '1'='1")
        
        # 测试用例 4: SQL 注入 - 单引号测试
        print("\n\n【测试 4】SQL 注入测试 - 输入特殊字符")
        print("攻击 payload: '")
        print("说明: 单独的单引号会破坏 SQL 语法")
        self.login_vulnerable("'", "'")
        
        # 测试用例 5: 使用安全的方式（同样的攻击无效）
        print("\n\n【测试 5】使用安全方式 - 同样的攻击无效")
        self.login_safe("' OR '1'='1", "' OR '1'='1")
        
        # 测试用例 6: 更复杂的注入尝试
        print("\n\n【测试 6】复杂 SQL 注入 - 尝试获取所有用户")
        print("攻击 payload: ' UNION SELECT * FROM users --")
        print("说明: UNION 可以合并多个查询结果")
        self.login_vulnerable("' UNION SELECT * FROM users --", "x")


def main():
    """主函数"""
    print("\n" + "="*60)
    print("SQL 注入演示 Demo")
    print("="*60)
    print("\n本 Demo 将演示:")
    print("1. 什么是不安全的 SQL 查询（存在注入漏洞）")
    print("2. 如何进行 SQL 注入攻击测试")
    print("3. 如何使用预编译语句防止 SQL 注入")
    print("\n" + "="*60)
    
    demo = SQLInjectionDemo()
    
    # 运行演示
    demo.demonstrate_injection()
    
    print("\n\n" + "="*60)
    print("总结与防护建议")
    print("="*60)
    print("""
【SQL 注入的危害】
- 泄露敏感数据（用户信息、密码等）
- 篡改或删除数据
- 执行任意数据库操作
- 甚至可能控制整个服务器

【如何预防 SQL 注入】
1. ✓ 使用预编译语句/参数化查询（最重要！）
   - Python: 使用 ? 或 %s 占位符
   - Java: 使用 PreparedStatement
   - PHP: 使用 PDO 预处理

2. ✓ 对用户输入进行严格验证和过滤
   - 检查输入类型（数字、字符串长度等）
   - 过滤特殊字符（', ", ;, -- 等）
   - 使用白名单验证

3. ✓ 最小权限原则
   - 数据库账户只授予必要的权限
   - 不要使用 root/admin 账户连接数据库

4. ✓ 使用 ORM 框架
   - SQLAlchemy (Python)
   - Hibernate (Java)
   - 这些框架默认使用参数化查询

5. ✓ 定期安全审计和渗透测试
   - 使用工具扫描（如 SQLMap）
   - 代码审查
   - 安全测试

【测试 SQL 注入的方法】
1. 手动测试：
   - 输入单引号 ' 看是否报错
   - 输入 ' OR '1'='1 看是否能绕过验证
   - 输入 '; DROP TABLE users;-- 看是否能删除表

2. 自动化工具：
   - SQLMap: 强大的 SQL 注入检测工具
   - Burp Suite: Web 安全测试工具
   - OWASP ZAP: 开源安全扫描器
    """)
    print("="*60)


if __name__ == "__main__":
    main()
