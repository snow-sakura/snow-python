# ！/usr/bin/env python
# -*- coding:utf-8-*-
# @Time     :  2026/4/8 20:23
# @Author   :  snow-sakura
# @File     :  Linux.py
# @Software :  PyCharm

# 1.你之前在公司使用 Linux 命令做什么？
# 回答思路： 结合测试工作场景回答。
# 查看日志：这是最常用的，通过 tail -f、grep 等命令查看服务器端日志，定位 Bug 是前端还是后端问题。
# 环境搭建与维护：安装测试环境所需的软件（如 MySQL、Tomcat、Python、Docker 等）。
# 部署代码：通过 Git 拉取代码，或者通过脚本部署测试包。
# 文件操作：上传下载测试数据文件，修改配置文件（如 vim 修改 .conf 文件）。
# 监控系统状态：使用 top、free 查看 CPU 和内存使用情况，辅助做性能测试。

# 2.在之前公司，测试环境使用的是哪个 Linux 版本？使用什么品牌？
# 回答思路： 这是一个经验性问题，通常回答主流版本即可。
# 版本：通常是 CentOS 7.x 或 Ubuntu 18.04/20.04 LTS。
# 品牌/发行版：CentOS（企业最常用，免费稳定）-- 官方但已经不再维护了7.x了、RedHat（企业级收费）、Ubuntu（开发环境常用）。乌班图

# 3.说一下你常用的 Linux 命令有哪些？
# 文件操作:ls cd pwd cp mv rm mkdir touch find
# 查看文件:cat tail head less more vim
# 搜索过滤:grep awk sed
# 系统管理:ps top kill df du free
# 网络相关:netstat ifconfig ping curl telnet
# 权限相关:chmod chown chgrp
# 压缩解压:tar zip gzip unzip

# 4.如何使用 Linux 命令查看后台日志？
# 回答思路： 重点在于动态查看和关键字搜索。
# 实时查看：tail -f filename.log（最常用，实时监控日志变化）。
# 查看末尾 N 行：tail -n 100 filename.log（查看最后 100 行）。
# 搜索关键字：grep "ERROR" filename.log（查找包含 ERROR 的行）。
# 组合使用：tail -f filename.log | grep "keyword"（实时监控并过滤特定关键字）。
# 翻页查看：less filename.log（按 Shift+G 到底部，按 / 搜索）。

# 5.如何使用 tar 命令压缩和解压 gz 包？
# 回答思路： 记住参数口诀。
# 解压 .tar.gz：tar -zxvf filename.tar.gz
# -z: 处理 gzip 属性
# -x: 解压 (extract)
# -v: 显示过程 (verbose)
# -f: 指定文件名 (file)
# 压缩为 .tar.gz：tar -zcvf filename.tar.gz /path/to/directory
# -c: 创建压缩包 (create)

# 6. 解释命令的含义 ls -la | grep log、ps -ef、kill -9 2543
# ls -la | grep log：
# ls -la：列出当前目录下所有文件（包括隐藏文件 -a）的详细信息（权限、大小等 -l）。
# |：管道符，将前一个命令的结果传给后一个命令。
# grep log：在列出的文件中筛选包含 "log" 字符的行。
# 整体含义：查看当前目录下所有文件名包含 "log" 的文件的详细信息。
# ps -ef：
# 查看系统当前所有的进程快照。
# -e：显示所有进程。
# -f：全格式显示（包括 UID, PID, PPID 等）。
# kill -9 2543：
# 强制杀死进程 ID (PID) 为 2543 的进程。
# -9：代表 SIGKILL 信号，强制终止，不管进程是否正在保存数据。

# 7.文件权限改为所有者读、所在的组写，其它用户执行，如何写命令？
# 回答思路： 考察 chmod 和数字权限法。
# 数字法：读(r)=4，写(w)=2，执行(x)=1。
# 所有者：读(4) -> 4
# 组用户：写(2) -> 2
# 其他用户：执行(1) -> 1
# 命令：chmod 421 filename
# 字符法：
# 命令：chmod u=r,g=w,o=x filename

# 8.重启网络服务的命令？
# 回答思路： 不同发行版略有不同。
# CentOS/RedHat (旧版)：service network restart
# CentOS/RedHat (新版 Systemd)：systemctl restart network
# Ubuntu/Debian：/etc/init.d/networking restart 或 systemctl restart networking

# 9.Linux 如何清空日志文件的内容？
# 回答思路： 不删除文件句柄，只是清空内容。
# 方法一（最常用）：> filename.log （重定向空内容进去）
# 方法二：echo "" > filename.log
# 方法三：cat /dev/null > filename.log
# 注意：不要直接 rm 删除，因为如果服务正在写入日志，删除后磁盘空间可能不会立即释放，且需要重启服务才能重新生成文件。

# 10.如何在 Linux 上做被测系统代码补丁的更新？
# 回答思路： 描述流程。
# 备份：先备份旧的程序包或配置文件。
# 停止服务：sh shutdown.sh 或 systemctl stop xxx。
# 替换文件：
# 如果是编译好的包：上传新包（rz 或 scp），解压覆盖。
# 如果是代码补丁：使用 git pull 拉取最新代码，或使用 patch 命令打补丁。
# 修改权限：确保新文件有执行权限。
# 启动服务：sh startup.sh。
# 验证：查看日志确认启动成功，访问接口验证。

# 11.已知程序名查询端口占用并杀掉占用端口的进程？
# 回答思路： 组合拳。
# 查端口：netstat -tunlp | grep 程序名 或 lsof -i:端口号。
# 查 PID：通过上一步得到 PID（进程号）。
# 杀进程：kill -9 PID。
# 一键命令：ps -ef | grep 程序名 | grep -v grep | awk '{print $2}' | xargs kill -9

# 12.Tomcat 中间件相关文件夹的作用？
# bin：存放启动（startup.sh）和关闭（shutdown.sh）脚本。
# conf：存放配置文件，最重要的是 server.xml（端口、虚拟主机配置）和 web.xml。
# logs：存放运行日志（catalina.out 是主要排错日志）。
# webapps：存放部署的 Web 应用程序（WAR 包或解压后的文件夹）。
# work：存放 JSP 编译后的 Servlet 源码和 Class 文件（Tomcat 运行时自动生成）。
# lib：存放 Tomcat 运行所需的 jar 包。

# 13.如何搭建测试环境？
# 回答思路： 描述一个通用的 LAMP/LNMP 或 Java 环境搭建流程。
# 准备机器：申请 Linux 服务器，检查网络连通性。
# 安装基础依赖：安装 JDK、Python、GCC 等。
# 安装中间件：安装 Tomcat/Nginx/Apache。
# 安装数据库：安装 MySQL/Oracle/Redis，并导入初始化数据。
# 部署应用：上传代码包，解压到指定目录，修改配置文件（数据库连接地址等）。
# 启动验证：启动服务，查看日志无报错，通过浏览器或 Postman 访问接口。

# 14.测试环境升级？环境升级失败后如何回滚？
# 升级：
# 通知相关人员（开发、产品）即将停机升级。
# 备份当前运行的程序和数据库。
# 停止服务。
# 部署新版本代码/脚本。
# 执行数据库变更脚本（如有）。
# 启动服务并验证。
# 回滚：
# 停止当前故障的新版本服务。
# 恢复备份的旧版本程序包。
# 如果数据库有变更且不可逆，需恢复数据库备份（这步风险较大，需慎重）。
# 启动旧版本服务，验证恢复正常。

# 15.怎么清屏？怎么退出当前命令？怎么执行睡眠？怎么查看当前用户 id？
# 清屏：clear 或快捷键 Ctrl + L。
# 退出当前命令：
# 终止运行中的程序：Ctrl + C。
# 退出登录/Shell：exit 或 Ctrl + D。
# 退出 vim 等编辑器：:q!。
# 执行睡眠：sleep 10（睡眠 10 秒，常用于脚本中）。
# 查看当前用户 ID：id（显示 UID 和 GID）或 whoami（只显示用户名

# 16.建立软链接（快捷方式），以及硬链接的命令。
# 软链接 (Symbolic Link)：类似于 Windows 快捷方式，可以跨分区，指向路径。
# 命令：ln -s /path/to/source /path/to/link
# 硬链接 (Hard Link)：指向同一个 inode，不能跨分区，不能对目录做硬链接。
# 命令：ln /path/to/source /path/to/link

# 17.查看文件内容有哪些命令可以使用？
# cat：查看小文件，显示全部内容。
# tac：倒序显示。
# more：分页查看，只能向下翻页。
# less：分页查看，支持上下翻页，支持搜索（最推荐）。
# head：查看文件开头几行（默认 10 行）。
# tail：查看文件末尾几行（默认 10 行）。
# vim / vi：编辑模式查看。

# 18.Linux 下命令有哪几种可使用的通配符？分别代表什么含义？
# *：匹配任意长度的任意字符（包括空字符）。例如 ls *.log。
# ?：匹配任意单个字符。例如 ls log_?.txt (匹配 log_1.txt, log_a.txt)。
# [...]：匹配括号内的任意一个字符。例如 ls file[123].txt。
# [a-z]：匹配范围内的字符。

# 19.用什么命令对一个文件的内容进行统计？（行号、单词数、字节数）
# 命令：wc (word count)
# wc -l filename：统计行数（常用，如统计用例数）。
# wc -w filename：统计单词数。
# wc -c filename：统计字节数。
# wc -m filename：统计字符数。

# 20.怎么使一个命令在后台运行？
# 方法一（&）：在命令末尾加 &。例如：python script.py &。
# 方法二（nohup）：使用 nohup 命令，即使退出终端也能运行。例如：nohup python script.py &。
# 方法三（screen/tmux）：使用多路复用工具，可以恢复会话。

# 21.后台任务调到前台执行使用什么命令？停...（题目显示不全，推测是停止后台任务）
# 后台调前台：
# 先用 jobs 查看后台任务编号（如 %1）。
# 使用 fg %1 将任务调到前台。
# 停止后台任务：
# 如果在前台：Ctrl + C。
# 如果在后台：使用 kill PID 或 kill %作业号。