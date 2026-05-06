import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

## 1、登录邮箱
# 第一个参数是 smtp 服务器，第二个参数是端口（QQ 邮箱使用 465 或 587）
try:
    # 方式一：使用 SSL 加密连接（推荐，端口 465）
    smtp = smtplib.SMTP_SSL('smtp.qq.com', port=465)
    print("SSL 连接成功...")

    # 使用用户名和授权码登录
    smtp.login("1070685200@qq.com", "cfucejuagtwhbedg")
    print("登录成功...")

    ## 2、写邮件
    content = "python学习自动化测试"
    # 创建带附件的邮件主题
    msg = MIMEMultipart()
    # 定义邮件主题
    msg['Subject'] = '自动化测试'
    # 发件人
    msg['From'] = '1070685200@qq.com'
    # 收件人
    msg['To'] = '1347530516@qq.com'
    # 三个参数：第一个参数是文本内容，如果是文本内容则写，第二个参数 plain 是设置文本格式，第三个参数 utf-8 是设置编码
    msg.attach(MIMEText(content, "plain", "utf-8"))

    # 创建邮件附件,传递当前目录下的龙虾.png
    attach = MIMEText(open("openclaw.png", "rb").read(), "base64", "utf-8")
    attach["Content-Type"] = "application/octet-stream"
    # 这里的filename 可以任意写，写什么名字，邮件中显示什么名字
    attach["Content-Disposition"] = 'attachment; filename="openclaw.png"'
    msg.attach(attach)

    ## 3、发送邮件
    # 三个参数：发件人，收件人，as_string() 是将 msg(MIMEText 或 MIMEMultipart 对象)为 str
    smtp.sendmail('1070685200@qq.com', '1347530516@qq.com', msg.as_string())
    print("邮件发送成功！")

    # 关闭
    smtp.quit()

except smtplib.SMTPAuthenticationError as e:
    print(f"SMTP 认证失败：{e}")
    print("请检查：1. 账号是否正确 2. 授权码是否正确 3. 是否开启了 SMTP 服务")
except smtplib.SMTPConnectError as e:
    print(f"SMTP 连接失败：{e}")
    print("请检查网络连接或尝试使用端口 587")
except Exception as e:
    print(f"发送失败：{e}")
