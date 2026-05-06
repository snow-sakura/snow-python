"""
SQL 注入演示 - Web 版本
使用 Flask 提供前端页面，可以直观地体验和测试 SQL 注入
"""

from flask import Flask, request, render_template_string, jsonify
import sqlite3
import os

app = Flask(__name__)
DB_PATH = "web_demo_users.db"


def init_database():
    """初始化数据库"""
    if os.path.exists(DB_PATH):
        os.remove(DB_PATH)
    
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            password TEXT NOT NULL,
            email TEXT,
            role TEXT DEFAULT 'user'
        )
    ''')
    
    test_users = [
        ('admin', 'admin123', 'admin@example.com', 'admin'),
        ('user1', 'password1', 'user1@example.com', 'user'),
        ('user2', 'password2', 'user2@example.com', 'user'),
        ('test', 'test123', 'test@example.com', 'user'),
    ]
    
    cursor.executemany(
        'INSERT INTO users (username, password, email, role) VALUES (?, ?, ?, ?)',
        test_users
    )
    
    conn.commit()
    conn.close()


# HTML 模板
HTML_TEMPLATE = '''
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>SQL 注入演示</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'Microsoft YaHei', Arial, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }
        
        .container {
            max-width: 1200px;
            margin: 0 auto;
        }
        
        h1 {
            text-align: center;
            color: white;
            margin-bottom: 30px;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
        }
        
        .warning-banner {
            background: #ff6b6b;
            color: white;
            padding: 15px;
            border-radius: 8px;
            margin-bottom: 20px;
            text-align: center;
            font-weight: bold;
        }
        
        .demo-section {
            background: white;
            border-radius: 12px;
            padding: 30px;
            margin-bottom: 20px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
        }
        
        .section-title {
            font-size: 24px;
            color: #333;
            margin-bottom: 20px;
            padding-bottom: 10px;
            border-bottom: 3px solid #667eea;
        }
        
        .login-form {
            display: grid;
            gap: 15px;
            max-width: 500px;
            margin: 0 auto;
        }
        
        .form-group {
            display: flex;
            flex-direction: column;
            gap: 5px;
        }
        
        label {
            font-weight: bold;
            color: #555;
        }
        
        input[type="text"],
        input[type="password"] {
            padding: 12px;
            border: 2px solid #ddd;
            border-radius: 6px;
            font-size: 16px;
            transition: border-color 0.3s;
        }
        
        input[type="text"]:focus,
        input[type="password"]:focus {
            outline: none;
            border-color: #667eea;
        }
        
        button {
            padding: 12px 24px;
            background: #667eea;
            color: white;
            border: none;
            border-radius: 6px;
            font-size: 16px;
            cursor: pointer;
            transition: background 0.3s;
        }
        
        button:hover {
            background: #5568d3;
        }
        
        .result-box {
            margin-top: 20px;
            padding: 20px;
            border-radius: 8px;
            background: #f8f9fa;
            border-left: 4px solid #667eea;
        }
        
        .result-box.success {
            background: #d4edda;
            border-left-color: #28a745;
        }
        
        .result-box.danger {
            background: #f8d7da;
            border-left-color: #dc3545;
        }
        
        .result-box.warning {
            background: #fff3cd;
            border-left-color: #ffc107;
        }
        
        .sql-display {
            background: #2d2d2d;
            color: #f8f8f2;
            padding: 15px;
            border-radius: 6px;
            font-family: 'Courier New', monospace;
            margin: 10px 0;
            overflow-x: auto;
        }
        
        .attack-tips {
            background: #e7f3ff;
            border: 2px solid #2196F3;
            border-radius: 8px;
            padding: 20px;
            margin-top: 20px;
        }
        
        .attack-tips h3 {
            color: #2196F3;
            margin-bottom: 15px;
        }
        
        .attack-tips ul {
            list-style: none;
            padding-left: 0;
        }
        
        .attack-tips li {
            padding: 8px;
            margin: 5px 0;
            background: white;
            border-radius: 4px;
            cursor: pointer;
            transition: background 0.3s;
        }
        
        .attack-tips li:hover {
            background: #d4edff;
        }
        
        .attack-tips code {
            background: #f0f0f0;
            padding: 2px 6px;
            border-radius: 3px;
            font-family: 'Courier New', monospace;
            color: #d63384;
        }
        
        .comparison {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 20px;
            margin-top: 20px;
        }
        
        @media (max-width: 768px) {
            .comparison {
                grid-template-columns: 1fr;
            }
        }
        
        .safe-badge {
            display: inline-block;
            background: #28a745;
            color: white;
            padding: 4px 12px;
            border-radius: 12px;
            font-size: 12px;
            margin-left: 10px;
        }
        
        .unsafe-badge {
            display: inline-block;
            background: #dc3545;
            color: white;
            padding: 4px 12px;
            border-radius: 12px;
            font-size: 12px;
            margin-left: 10px;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>🔐 SQL 注入演示系统</h1>
        
        <div class="warning-banner">
            ⚠️ 警告：这是一个教学演示系统，展示 SQL 注入漏洞及其防护方法
        </div>
        
        <!-- 不安全的登录 -->
        <div class="demo-section">
            <h2 class="section-title">
                ❌ 不安全的登录方式
                <span class="unsafe-badge">存在 SQL 注入漏洞</span>
            </h2>
            
            <form method="POST" action="/login/unsafe" class="login-form">
                <div class="form-group">
                    <label for="unsafe_username">用户名：</label>
                    <input type="text" id="unsafe_username" name="username" 
                           placeholder="尝试输入: admin' --" required>
                </div>
                
                <div class="form-group">
                    <label for="unsafe_password">密码：</label>
                    <input type="password" id="unsafe_password" name="password" 
                           placeholder="任意密码">
                </div>
                
                <button type="submit">登录（不安全）</button>
            </form>
            
            {% if unsafe_result %}
            <div class="result-box {{ unsafe_result.type }}">
                <h3>执行结果：</h3>
                <p>{{ unsafe_result.message }}</p>
                
                <h4 style="margin-top: 15px;">执行的 SQL 语句：</h4>
                <div class="sql-display">{{ unsafe_result.sql }}</div>
                
                {% if unsafe_result.user_info %}
                <h4>查询到的用户信息：</h4>
                <pre>{{ unsafe_result.user_info }}</pre>
                {% endif %}
            </div>
            {% endif %}
        </div>
        
        <!-- 安全的登录 -->
        <div class="demo-section">
            <h2 class="section-title">
                ✅ 安全的登录方式
                <span class="safe-badge">已防止 SQL 注入</span>
            </h2>
            
            <form method="POST" action="/login/safe" class="login-form">
                <div class="form-group">
                    <label for="safe_username">用户名：</label>
                    <input type="text" id="safe_username" name="username" 
                           placeholder="尝试输入: ' OR '1'='1" required>
                </div>
                
                <div class="form-group">
                    <label for="safe_password">密码：</label>
                    <input type="password" id="safe_password" name="password" 
                           placeholder="任意密码">
                </div>
                
                <button type="submit">登录（安全）</button>
            </form>
            
            {% if safe_result %}
            <div class="result-box {{ safe_result.type }}">
                <h3>执行结果：</h3>
                <p>{{ safe_result.message }}</p>
                
                <h4 style="margin-top: 15px;">执行的 SQL 语句：</h4>
                <div class="sql-display">{{ safe_result.sql }}</div>
                
                {% if safe_result.user_info %}
                <h4>查询到的用户信息：</h4>
                <pre>{{ safe_result.user_info }}</pre>
                {% endif %}
            </div>
            {% endif %}
        </div>
        
        <!-- 攻击示例 -->
        <div class="demo-section">
            <h2 class="section-title">💡 SQL 注入攻击示例（点击自动填充）</h2>
            
            <div class="attack-tips">
                <h3>常见 SQL 注入 Payload：</h3>
                <ul>
                    <li onclick="fillUnsafeForm('admin\' --', 'anything')">
                        <strong>注释绕过：</strong> <code>admin' --</code>
                        <br><small>说明：-- 是 SQL 注释符号，后面的密码验证被忽略</small>
                    </li>
                    <li onclick="fillUnsafeForm('\' OR \'1\'=\'1', '\' OR \'1\'=\'1')">
                        <strong>OR 条件注入：</strong> <code>' OR '1'='1</code>
                        <br><small>说明：'1'='1' 永远为真，可以绕过密码验证</small>
                    </li>
                    <li onclick="fillUnsafeForm('\' OR 1=1 --', 'x')">
                        <strong>数字条件注入：</strong> <code>' OR 1=1 --</code>
                        <br><small>说明：1=1 永远为真，获取所有用户</small>
                    </li>
                    <li onclick="fillUnsafeForm('\'; DROP TABLE users;--', 'x')">
                        <strong>删除表攻击：</strong> <code>'; DROP TABLE users;--</code>
                        <br><small>说明：尝试删除用户表（危险！）</small>
                    </li>
                    <li onclick="fillUnsafeForm('\' UNION SELECT * FROM users --', 'x')">
                        <strong>UNION 联合查询：</strong> <code>' UNION SELECT * FROM users --</code>
                        <br><small>说明：尝试获取所有用户数据</small>
                    </li>
                </ul>
            </div>
        </div>
        
        <!-- 防护建议 -->
        <div class="demo-section">
            <h2 class="section-title">🛡️ 如何预防 SQL 注入</h2>
            
            <div style="line-height: 1.8;">
                <h3 style="color: #667eea; margin: 15px 0 10px 0;">1. 使用预编译语句（最重要！）</h3>
                <div class="sql-display">
# ❌ 不安全 - 字符串拼接
sql = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"

# ✅ 安全 - 参数化查询
sql = "SELECT * FROM users WHERE username=? AND password=?"
cursor.execute(sql, (username, password))
                </div>
                
                <h3 style="color: #667eea; margin: 15px 0 10px 0;">2. 输入验证和过滤</h3>
                <ul style="margin-left: 20px;">
                    <li>检查输入类型和长度</li>
                    <li>过滤特殊字符（', ", ;, -- 等）</li>
                    <li>使用白名单验证</li>
                </ul>
                
                <h3 style="color: #667eea; margin: 15px 0 10px 0;">3. 最小权限原则</h3>
                <ul style="margin-left: 20px;">
                    <li>数据库账户只授予必要权限</li>
                    <li>不要使用 root/admin 账户连接数据库</li>
                </ul>
                
                <h3 style="color: #667eea; margin: 15px 0 10px 0;">4. 使用 ORM 框架</h3>
                <ul style="margin-left: 20px;">
                    <li>SQLAlchemy (Python)</li>
                    <li>Hibernate (Java)</li>
                    <li>这些框架默认使用参数化查询</li>
                </ul>
            </div>
        </div>
    </div>
    
    <script>
        function fillUnsafeForm(username, password) {
            document.getElementById('unsafe_username').value = username;
            document.getElementById('unsafe_password').value = password;
            
            // 滚动到表单
            document.querySelector('.demo-section').scrollIntoView({ 
                behavior: 'smooth' 
            });
            
            // 高亮显示
            document.getElementById('unsafe_username').style.background = '#fff3cd';
            setTimeout(() => {
                document.getElementById('unsafe_username').style.background = '';
            }, 1000);
        }
    </script>
</body>
</html>
'''


@app.route('/')
def index():
    """首页"""
    return render_template_string(HTML_TEMPLATE, 
                                  unsafe_result=None, 
                                  safe_result=None)


@app.route('/login/unsafe', methods=['POST'])
def login_unsafe():
    """不安全的登录 - 存在 SQL 注入漏洞"""
    username = request.form.get('username', '')
    password = request.form.get('password', '')
    
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # ❌ 危险！直接拼接 SQL
    sql = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"
    
    try:
        cursor.execute(sql)
        result = cursor.fetchone()
        
        if result:
            user_info = f"ID: {result[0]}\n用户名: {result[1]}\n邮箱: {result[3]}\n角色: {result[4]}"
            return render_template_string(HTML_TEMPLATE,
                                        unsafe_result={
                                            'type': 'danger',
                                            'message': '⚠️ 登录成功！（这是危险的，说明存在 SQL 注入漏洞）',
                                            'sql': sql,
                                            'user_info': user_info
                                        },
                                        safe_result=None)
        else:
            return render_template_string(HTML_TEMPLATE,
                                        unsafe_result={
                                            'type': 'warning',
                                            'message': '✗ 登录失败：用户名或密码错误',
                                            'sql': sql,
                                            'user_info': None
                                        },
                                        safe_result=None)
    except Exception as e:
        return render_template_string(HTML_TEMPLATE,
                                    unsafe_result={
                                        'type': 'danger',
                                        'message': f'✗ 数据库错误：{str(e)}',
                                        'sql': sql,
                                        'user_info': None
                                    },
                                    safe_result=None)
    finally:
        conn.close()


@app.route('/login/safe', methods=['POST'])
def login_safe():
    """安全的登录 - 使用预编译语句"""
    username = request.form.get('username', '')
    password = request.form.get('password', '')
    
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # ✅ 安全！使用参数化查询
    sql = "SELECT * FROM users WHERE username=? AND password=?"
    
    try:
        cursor.execute(sql, (username, password))
        result = cursor.fetchone()
        
        if result:
            user_info = f"ID: {result[0]}\n用户名: {result[1]}\n邮箱: {result[3]}\n角色: {result[4]}"
            return render_template_string(HTML_TEMPLATE,
                                        unsafe_result=None,
                                        safe_result={
                                            'type': 'success',
                                            'message': '✓ 登录成功！（使用安全的参数化查询）',
                                            'sql': sql + f"\n参数: ('{username}', '{password}')",
                                            'user_info': user_info
                                        })
        else:
            return render_template_string(HTML_TEMPLATE,
                                        unsafe_result=None,
                                        safe_result={
                                            'type': 'success',
                                            'message': '✓ 登录失败：用户名或密码错误（即使输入恶意代码也不会执行）',
                                            'sql': sql + f"\n参数: ('{username}', '{password}')",
                                            'user_info': None
                                        })
    except Exception as e:
        return render_template_string(HTML_TEMPLATE,
                                    unsafe_result=None,
                                    safe_result={
                                        'type': 'danger',
                                        'message': f'✗ 数据库错误：{str(e)}',
                                        'sql': sql,
                                        'user_info': None
                                    })
    finally:
        conn.close()


if __name__ == '__main__':
    print("\n" + "="*60)
    print("SQL 注入 Web 演示系统")
    print("="*60)
    print("\n正在初始化数据库...")
    init_database()
    print("✓ 数据库初始化完成\n")
    print("访问地址: http://127.0.0.1:5000")
    print("按 Ctrl+C 停止服务器\n")
    print("="*60 + "\n")
    
    app.run(debug=True, host='127.0.0.1', port=5000)
