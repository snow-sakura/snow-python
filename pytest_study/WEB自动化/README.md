# WEB自动化测试框架使用说明

## 📁 目录结构

```
WEB自动化/
├── config/                 # 配置文件目录
│   ├── __init__.py
│   ├── log_config.py      # 日志配置
│   └── report_config.py   # 测试报告配置
├── test_data/             # 测试数据目录
│   ├── __init__.py
│   ├── data_loader.py     # 数据加载器
│   ├── login_test_data.py # 登录测试数据生成
│   └── login_test_cases.xlsx  # Excel 测试数据文件（运行后生成）
├── test_scripts/          # 测试脚本目录
│   ├── __init__.py
│   └── test_login_data_driven.py  # 数据驱动登录测试
├── logs/                  # 日志输出目录（自动生成）
├── reports/               # 测试报告目录（自动生成）
│   ├── test_results_*     # Allure 原始结果
│   └── login_test_report_* # HTML 报告
├── login_page.py          # 页面对象封装
├── requirements.txt       # 依赖包列表
└── README.md             # 使用说明
```

## 🚀 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 准备 ChromeDriver

确保 chromedriver.exe 在以下位置之一：
- `D:\DevOps\BrowserDriver\chrome\chromedriver.exe`
- `D:\sakura-project\chromedriver.exe`
- 或添加到 PATH 环境变量

### 3. 生成测试数据

首次运行需要生成 Excel 测试数据文件：

```bash
cd test_data
python login_test_data.py
```

这将在 `test_data/` 目录下生成 `login_test_cases.xlsx` 文件。

### 4. 运行测试

#### 方式一：运行完整测试（推荐）

```bash
python test_scripts/test_login_data_driven.py
```

这将：
- ✅ 从 Excel 读取测试数据
- ✅ 执行所有登录测试用例
- ✅ 实时显示日志到控制台
- ✅ 生成日志文件到 `logs/` 目录
- ✅ 生成 Allure 测试报告到 `reports/` 目录
- ✅ 自动在浏览器中打开报告

#### 方式二：使用 pytest 直接运行

```bash
pytest test_scripts/test_login_data_driven.py -v --alluredir=./reports/results
```

查看实时日志输出：
```bash
pytest test_scripts/test_login_data_driven.py -v -s -o log_cli=true
```

### 5. 查看测试报告

测试完成后，报告会自动在浏览器中打开。

手动打开报告：
```bash
# 方式 1: 使用 allure 命令
allure serve ./reports/test_results_时间戳

# 方式 2: 打开生成的 HTML 报告
# 在浏览器中打开：reports/login_test_report_时间戳/index.html
```

## 📊 测试数据格式

Excel 文件格式 (`login_test_cases.xlsx`)：

| username | password | expected_url | test_case_name | expected_result |
|----------|----------|--------------|----------------|-----------------|
| admin | Wxh123456 | http://.../my.html | 正常登录 | True |
| admin | (空) | http://.../login | 空密码登录 | False |

**字段说明：**
- `username`: 用户名
- `password`: 密码
- `expected_url`: 预期跳转 URL
- `test_case_name`: 测试用例名称
- `expected_result`: 预期结果（True=成功，False=失败）

## 🔧 自定义配置

### 修改测试数据

编辑 `test_data/login_test_cases.xlsx` 添加或修改测试用例。

### 修改日志级别

在 `test_scripts/test_login_data_driven.py` 中：

```python
logger = init_logger("LoginTest", level=logging.DEBUG)  # DEBUG, INFO, WARNING, ERROR
```

### 修改报告配置

编辑 `config/report_config.py` 自定义报告目录和命名规则。

## 📝 输出说明

### 控制台输出

```
============================================================
✓ 测试通过：正常登录
  用户名：admin
  结果：登录成功
  URL: http://8.141.14.188:8080/zentao/my.html
============================================================
```

### 日志文件

位置：`logs/LoginTest_YYYYMMDD_HHMMSS.log`

内容包含：
- 测试执行时间
- 每个步骤的详细信息
- 断言结果
- 错误信息（如果有）

### 测试报告

位置：`reports/login_test_report_时间戳/`

包含：
- HTML 格式的可视化报告
- 测试用例统计（总数、通过、失败）
- 每个测试的详细步骤
- 错误截图（如果配置）
- 执行时间趋势

## ⚠️ 注意事项

1. **ChromeDriver 版本匹配**：确保 chromedriver 与 Chrome 浏览器版本匹配
2. **网络访问**：测试目标地址需要可访问
3. **Excel 文件**：首次运行前需要生成 `login_test_cases.xlsx`
4. **Allure CLI**：如需生成 HTML 报告，需安装 Allure CLI 工具

## 🛠️ 故障排查

### 问题：找不到 ChromeDriver

**解决方案：**
1. 下载对应版本的 chromedriver.exe
2. 放到推荐的目录中
3. 或添加到 PATH 环境变量

### 问题：openpyxl 未安装

**解决方案：**
```bash
pip install openpyxl
```

### 问题：Allure 报告无法生成

**解决方案：**
1. 安装 Allure CLI: https://docs.qameta.io/allure/
2. 验证安装：`allure --version`
3. 重启终端使环境变量生效

## 📦 扩展功能

### 添加新的测试类型

1. 在 `test_data/` 目录创建新的数据加载函数
2. 在 `test_scripts/` 目录创建对应的测试脚本
3. 使用 `@pytest.mark.parametrize` 装饰器实现数据驱动

### 集成 CI/CD

```yaml
# Jenkins/GitLab CI 示例
stages:
  - test
  
test:
  script:
    - pip install -r requirements.txt
    - python test_scripts/test_login_data_driven.py
  artifacts:
    reports:
      junit: reports/junit.xml
      html: reports/login_test_report_*/
```

## 📞 技术支持

如有问题，请检查：
1. `logs/` 目录下的日志文件
2. 控制台输出的错误信息
3. ChromeDriver 和 Chrome 版本是否匹配
