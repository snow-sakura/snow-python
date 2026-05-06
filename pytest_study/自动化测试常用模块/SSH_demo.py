## python 实现ssh远程连接
from sys import stdin

import paramiko

## 1、创建ＳＳＨ链接对象
ssh = paramiko.SSHClient()
## 2、连接服务器
ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
# 使用私钥文件连接
private_key = paramiko.RSAKey.from_private_key_file(r'D:\DevOps\Key\snow.pem')
ssh.connect(hostname='118.89.120.94', port=22, username='ubuntu', pkey=private_key)
# ssh.connect(hostname='118.89.120.94', port=22, username='ubuntu', password='Wxh598356196@#')
## 3、执行命令
stdin, stdout, stderr = ssh.exec_command('ifconfig -a')
## 4、获取结果
res = stdout.read()
print(res.decode('utf-8'))
## 5、关闭链接
ssh.close()