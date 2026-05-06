================================================================================
                    WEB自动化测试框架 - 完整目录结构
================================================================================

D:\sakura-project\snow-prject\snow-python\WEB自动化/
│
├── 📁 config/                          # 配置模块
│   ├── __init__.py                    # 包初始化
│   ├── log_config.py                  # 日志配置 ⭐
│   │   ├── LogConfig 类               # 日志配置类
│   │   ├── init_logger()              # 初始化日志
│   │   └── get_logger()               # 获取日志实例
│   │
│   └── report_config.py               # 报告配置 ⭐
│       ├── ReportConfig 类            # 报告配置类
│       ├── create_results_dir()       # 创建结果目录
│       ├── generate_html_report()     # 生成 HTML 报告
│       └── open_report_in_browser()   # 浏览器打开报告
│
├── 📁 test_data/                       # 测试数据
│   ├── __init__.py                    # 包初始化
│   ├── data_loader.py                 # 数据加载器 ⭐
│   │   ├── TestDataLoader 类          # 数据加载类
│   │   ├── load_from_excel()          # Excel 加载
│   │   ├── load_from_json()           # JSON 加载
│   │   └── get_login_test_data()      # 快捷函数
│   │
│   ├── login_test_data.py             # 测试数据生成 📝
│   │   └── create_test_data_excel()   # 创建 Excel
│   │
│   └── login_test_cases.xlsx          # Excel 测试数据 (运行后生成) 📊
│
├── 📁 test_scripts/                    # 测试脚本
│   ├── __init__.py                    # 包初始化
│   └── test_login_data_driven.py      # 数据驱动测试 ⭐⭐⭐
│       ├── TestLoginDataDriven 类     # 测试类
│       │   ├── driver fixture         # WebDriver 创建
│       │   ├── login_page fixture     # LoginPage 创建
│       │   └── test_login()           # 参数化测试方法
│       │
│       └── run_tests()                # 运行测试函数
│
├── 📁 logs/                            # 日志目录 (自动生成) 📝
│   ├── .gitkeep                       # Git 占位文件
│   └── LoginTest_YYYYMMDD_HHMMSS.log  # 日志文件
│
├── 📁 reports/                         # 报告目录 (自动生成) 📊
│   ├── .gitkeep                       # Git 占位文件
│   ├── test_results_时间戳/           # Allure 原始结果
│   └── login_test_report_时间戳/      # HTML 报告
│
├── login_page.py                      # 页面对象封装 ⭐⭐
│   ├── LoginPage 类                   # 登录页面对象
│   │   ├── open()                     # 打开页面 (3s 等待)
│   │   ├── login()                    # 执行登录 (3s 等待)
│   │   ├── is_logged_in()             # 检查登录状态
│   │   ├── get_error_message()        # 获取错误信息
│   │   ├── get_current_url()          # 获取当前 URL
│   │   ├── get_page_title()           # 获取页面标题
│   │   └── quit()                     # 关闭浏览器 (3s 等待)
│   │
│   └── create_driver()                # 创建 WebDriver
│
├── run_all_tests.py                   # 快速启动脚本 🚀
├── example_usage.py                   # 示例使用脚本 📖
├── pytest.ini                         # pytest 配置文件 ⚙️
├── requirements.txt                   # Python 依赖包 📦
│
├── README.md                          # 详细文档 📘
├── QUICKSTART.md                      # 快速开始指南 🏃
├── PROJECT_STRUCTURE.md               # 项目结构说明 📐
└── DIRECTORY_TREE.md                  # 本文件 🌳

================================================================================
                              核心特性说明
================================================================================

⭐ 数据驱动测试
   └─> 从 Excel 自动读取测试数据，无需硬编码在代码中
   └─> 修改测试用例只需编辑 Excel 文件

⭐ 实时日志输出
   └─> 控制台实时显示测试进度
   └─> 日志文件记录详细信息（包含时间戳、级别、消息）

⭐ 自动生成报告
   └─> Allure 格式测试报告
   └─> HTML 可视化界面
   └─> 自动在浏览器中打开

⭐ 自动分类存储
   └─> test_data/ 存放测试数据
   └─> logs/ 存放日志文件
   └─> reports/ 存放测试报告
   └─> test_scripts/ 存放测试脚本

⭐ 页面对象封装
   └─> 业务逻辑与底层 API 分离
   └─> 提高代码复用性和可维护性

================================================================================
                             快速上手三步曲
================================================================================

第一步：安装依赖
    pip install -r requirements.txt

第二步：生成测试数据
    python test_data/login_test_data.py

第三步：运行测试
    python run_all_tests.py

查看结果:
    - 控制台：实时输出测试结果
    - 日志：logs/LoginTest_时间戳.log
    - 报告：reports/login_test_report_时间戳/index.html

================================================================================
                             文件用途速查表
================================================================================

📝 需要经常修改的文件:
   - test_data/login_test_cases.xlsx (测试用例数据)

⚙️ 偶尔修改的文件:
   - test_scripts/test_login_data_driven.py (测试逻辑)
   - login_page.py (页面操作封装)
   - requirements.txt (添加新包)

❌ 基本不需要修改的文件:
   - config/log_config.py (日志配置)
   - config/report_config.py (报告配置)
   - test_data/data_loader.py (数据加载器)
   - pytest.ini (pytest 配置)

================================================================================
                             数据流向图
================================================================================

Excel 测试数据 (test_data/)
         ↓
    数据加载器 (data_loader.py)
         ↓
    测试脚本 (test_scripts/)
         ↓
    页面对象 (login_page.py)
         ↓
Selenium WebDriver (浏览器)
         ↓
    生成日志 (logs/) + 生成报告 (reports/)

================================================================================
                             关键亮点
================================================================================

✅ 零硬编码测试数据 - 全部从 Excel 读取
✅ 开箱即用 - 一键运行所有测试
✅ 实时反馈 - 控制台即时显示测试结果
✅ 完整追溯 - 详细日志记录每个步骤
✅ 可视化报告 - Allure 美观的报告界面
✅ 自动分类 - 不同类型的文件自动归类
✅ 易于扩展 - 添加新测试只需增加 Excel 行

================================================================================
