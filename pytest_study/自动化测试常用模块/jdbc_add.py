## jdbc数据库操作
import jaydebeapi

from Pytest.test_demo05 import user

'''
mysql:
    类名:com.mysql.cj.jdbc.Driver
    url模版:jdbc:mysql://{ip}:{port}/{database}?serverTimezone=Asia/Shanghai&useSSl=false
    添加文件：mysql-connector-java-8.0.17.jar
'''
## 1、配置参数
driver_name = 'com.mysql.cj.jdbc.Driver'
url = 'jdbc:mysql://127.0.0.1:3306/test?serverTimezone=Asia/Shanghai&useSSl=false'
jar_file = 'mysql-connector-j-8.4.0.jar'
user = 'root'
password = 'wxh123456'

## 2、创建连接
connect = jaydebeapi.connect(driver_name, url, [user, password], jar_file)
connect.jconn.setAutoCommit(False)
## 3、创建游标
try:
    with connect.cursor() as cursor:
        ## 4、执行SQL语句
        sql = "insert into user(name,userid) values ('王五',3)"
        cursor.execute(sql)
        connect.commit()
        ## 5、获取结果
        # result = cursor.fetchall()
        # for item in result:
        #     print(item)
except Exception as e:
    ## 6、事务处理
    connect.rollback()
    print(e)
finally:
    ## 7、关闭连接
    connect.close()






