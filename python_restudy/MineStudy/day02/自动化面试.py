# ！/usr/bin/env python
# -*- coding:utf-8-*-
# @Time     :  2026/4/8 14:29
# @Author   :  snow-sakura
# @File     :  自动化面试.py
# @Software :  PyCharm

# 1.Web自动化中定位不到元素的原因有哪些？
# 定位器错误：XPath、CSS选择器写错，或者ID/Name发生变化。
# 元素未加载：页面还没加载完就尝试定位，需要加等待（显式或隐式）。
# Iframe嵌套：元素在Iframe中，未先切换到该Iframe。
# 多窗口/句柄：元素在新打开的标签页中，未切换窗口句柄。
# 元素不可见：元素存在但在视口外，或被遮挡（如弹窗、Loading层）。
# 动态ID：元素ID是动态生成的，每次刷新都不一样。

# 2. 如何保证自动化测试的稳定性？
# 使用显式等待：代替强制睡眠，等待元素特定状态（可见、可点击）。
# 健壮的定位策略：优先使用ID，其次使用稳定的XPath或CSS，避免绝对路径。
# 异常处理与重试：捕获异常并进行截图，关键步骤设置失败重试机制。
# 环境隔离：测试环境与开发环境分离，保证数据干净。
# PO模式设计：页面与测试逻辑分离，便于维护。
# 无头模式慎用：调试时尽量用有头模式，因为无头模式有时渲染行为不同。

# 3. Web自动化中如何处理alert弹窗？
# 使用Selenium的 switch_to.alert 方法：
# alert.accept()：点击“确定”。
# alert.dismiss()：点击“取消”。
# alert.text：获取弹窗文本。
# alert.send_keys()：如果弹窗有输入框，输入内容。
#
# 4. Web自动化测试中显式等待，隐式等待的区别？
# 隐式等待：全局设置，对所有元素生效。如果元素在设定时间内出现就继续，否则抛出异常。它只判断元素是否存在于DOM中。
# 显式等待：针对特定元素设置。可以等待更复杂的条件（如元素可见、可点击、文本包含某字符等），灵活性更高，推荐使用。

# 5. 验证码是怎么处理的？
# 开发协助（最常用）：在测试环境设置一个“万能验证码”或关闭验证码校验。
# Cookie绕过：手动登录后保存Cookie，自动化脚本直接加载Cookie跳过登录。
# OCR识别：使用Tesseract等库识别简单验证码（准确率不稳定）。
# 打码平台：调用第三方付费API识别。


# 6. Selenium中如何处理多窗口？
# 获取当前所有窗口句柄：driver.window_handles。
# 遍历句柄列表，使用 driver.switch_to.window(handle) 切换到目标窗口。
# 通常根据窗口标题或URL来判断哪个是目标窗口。

# 7. 你是如何处理iframe里面元素定位的？
# 必须先切换进去，操作完再切出来：
# 切入：driver.switch_to.frame("iframe的id或name") 或 传入iframe元素对象。
# 切出：driver.switch_to.default_content() 回到主文档，或 parent_frame() 回到上一层。
#
# 8. Webdriver中关闭浏览器的quit和close有什么区别？
# close()：关闭当前焦点所在的窗口。如果只有一个窗口，浏览器进程可能结束；如果有多个，只关当前页。
# quit()：退出驱动，关闭所有关联的窗口并结束浏览器进程。
#
# 9. 对于属性动态变化的元素如何处理？
# XPath轴定位：利用相对位置（如 //label[text()='用户名']/following-sibling::input）。
# 包含匹配：使用 contains() 函数，如 //div[contains(@id, 'dynamic_part')]。
# CSS属性匹配：使用 [attr*='value']。
# 层级定位：找其父级或兄弟节点中属性稳定的元素进行定位。

# 10. 日历这种Web表单你是如何处理的？
# 非原生控件（HTML div实现）：直接点击日期元素（需处理月份切换逻辑）。
# 原生控件：如果点击后是系统日历，通常无法直接操作，需用JavaScript直接修改input框的 value 值。

# 11. 如何处理下拉菜单？
# Select标签：如果是 <select> 标签，使用Selenium的 Select 类，
# 调用 select_by_visible_text, select_by_value, select_by_index
# 非Select标签（如ul/li）：当作普通元素处理，先点击下拉框触发显示，再点击具体的选项元素。

# 12. 怎么验证元素是enabled/disabled/checked状态？
# element.is_enabled()：判断是否可用。
# element.is_selected()：判断是否被选中（如单选框、复选框）。
# element.is_displayed()：判断是否可见。

# 13. 如何实现文件上传？
# Input标签：直接对 <input type="file"> 元素使用 send_keys("文件的绝对路径")。
# 非Input（Flash/JS）：Selenium无法处理系统原生窗口，需借助 AutoIt、Robot 类（Java）或 pywin32（Python）等第三方工具模拟键盘鼠标操作。

# 14. 在Selenium中如何实现用例执行失败才截图？
# 通常结合测试框架（如Pytest或Unittest）的钩子函数：
# Pytest：在 conftest.py 中使用 pytest_runtest_makereport 或 pytest_exception_interact 钩子，判断 report.when == "call" and report.failed 时执行截图代码。
# Unittest：重写 tearDown 方法，检查 self._outcome.errors 或 sys.exc_info() 是否有异常

# 15. 数据库你们是在什么时候去校验的，哪些场景使用到了？
# 时机：通常在接口自动化或UI操作完成后，验证数据是否落库成功。
# 场景：
# 注册功能：验证用户表是否新增记录。
# 订单支付：验证订单状态是否更新为“已支付”。
# 数据清理：测试前准备数据或测试后清理脏数据。

# 16. 自动化测试产生误报怎么办？
# 分析日志：确认是代码Bug、环境问题还是脚本不稳定。
# 重跑机制：如果是偶发（如网络波动），设置失败自动重跑1次。
# 优化等待：如果是元素加载慢，优化显式等待条件。
# 隔离数据：确保测试数据不冲突。

# 17. 自动化测试过程中，你遇到了哪些问题，是如何解决的？
# (这是一个开放性问题，建议结合实际情况回答，例如：)
# 问题：元素定位不稳定。
# 解决：引入显式等待，优化XPath。
# 问题：验证码拦截。
# 解决：找开发加后门开关。
# 问题：Iframe嵌套。
# 解决：封装切换Iframe的方法。

# 18. 举例说明一下你在自动化测试过程中主要用到了哪些Python库？遇到过哪些异常？
# 库：selenium (核心), pytest (框架), requests (接口), pymysql (数据库), openpyxl (读取Excel), logging (日志), allure-pytest (报告)。
# 异常：
# NoSuchElementException：元素找不到。
# TimeoutException：等待超时。
# ElementNotInteractableException：元素不可交互（被遮挡或未激活）。
# StaleElementReferenceException：元素过期（页面刷新了，但还引用旧元素）。

# 19. 说说你对数据驱动和关键字驱动的理解？
# 数据驱动：测试脚本与数据分离。同一套脚本，通过读取外部文件（Excel, CSV, YAML）中的不同数据，实现多组数据的测试。
# 关键字驱动：将操作封装成关键字（如 "Click", "Input"）。测试用例由关键字和数据组成，非技术人员也能编写用例。它是数据驱动的高级形式。
#
# 20. 什么是PO模式？为什么要使用它？
# 定义：Page Object模式，将页面封装成对象。
# 页面层：封装元素定位和页面操作（如“登录”、“点击搜索”）断言等。
# 测试层：只调用页面层的方法，组织业务逻辑。
# 原因（优点）：
# 高内聚低耦合：UI变化只需修改页面层，测试层不动。
# 代码复用：多个用例共用登录等操作。
# 可读性强：测试代码像自然语言，易于维护。