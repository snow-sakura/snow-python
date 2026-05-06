# 快速开始指南 - 5 分钟上手

## 🎯 目标
实现测试数据与测试脚本分离，自动读取 Excel 数据运行测试，生成日志和报告。

## 📋 前提条件
1. Python 3.6+
2. Chrome 浏览器
3. chromedriver.exe（放在 `D:\DevOps\BrowserDriver\chrome\` 或添加到 PATH）

## 🚀 三步开始测试

### 第一步：安装依赖（首次运行）

```bash
cd D:\sakura-project\snow-prject\snow-python\WEB自动化
pip install -r requirements.txt
```

### 第二步：生成测试数据（首次运行）

```bash
python test_data/login_test_data.py
```

这会在 `test_data/` 目录生成 `login_test_cases.xlsx` 文件。

### 第三步：运行测试

**方式 1：使用快速启动脚本（推荐）**
```bash
python run_all_tests.py
```

**方式 2：直接运行测试脚本**
```bash
python test_scripts/test_login_data_driven.py
```

**方式 3：使用 pytest 命令**
```bash
pytest test_scripts/test_login_data_driven.py -v
```

## 📊 查看结果

### 控制台实时输出
```
============================================================
✓ 测试通过：正常登录
  用户名：admin
  结果：登录成功
  URL: http://8.141.14.188:8080/zentao/my.html
============================================================
```

### 日志文件
位置：`logs/LoginTest_时间戳.log`

### 测试报告
位置：`reports/login_test_report_时间戳/index.html`

报告会自动在浏览器中打开！

## 🔄 修改测试数据

用 Excel 打开 `test_data/login_test_cases.xlsx`，添加或修改测试用例：

| username | password | expected_url | test_case_name | expected_result |
|----------|----------|--------------|----------------|-----------------|
| admin | Wxh123456 | http://.../my.html | 正常登录 | TRUE |
| test | 123456 | http://.../login | 测试用户 | FALSE |

保存后重新运行测试即可！

## ⚙️ 核心特性

✅ **数据驱动**: 测试数据存储在 Excel，与代码分离  
✅ **自动读取**: 自动从 Excel 加载测试数据  
✅ **实时日志**: 控制台和文件同时输出日志  
✅ **自动生成报告**: Allure 格式测试报告  
✅ **自动分类**: logs、reports、test_data 自动分类存储  

## 🛠️ 常用命令

```bash
# 运行所有测试
python run_all_tests.py

# 运行单个测试文件
pytest test_scripts/test_login_data_driven.py -v

# 查看详细日志
pytest test_scripts/test_login_data_driven.py -v -s -o log_cli=true

# 生成 Allure 报告
allure serve reports/allure_results

# 查看帮助
python example_usage.py
```

## ❓ 遇到问题？

### 找不到 ChromeDriver
```bash
# 下载 chromedriver.exe
# 放到 D:\DevOps\BrowserDriver\chrome\
# 或添加到 PATH 环境变量
```

### openpyxl 未安装
```bash
pip install openpyxl
```

### Allure 报告无法生成
```bash
# 安装 Allure CLI
# 下载地址：https://docs.qameta.io/allure/
# 或使用在线查看：allure serve reports/allure_results
```

## 📖 更多文档

详细文档请查看：[README.md](README.md)

交互式演示请运行：
```bash
python example_usage.py
```

## 🎉 开始测试吧！

```bash
python run_all_tests.py
```
