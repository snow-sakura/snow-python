## python - mysql 操作
import pymysql


## 1、数据库连接
connection = pymysql.connect(
    host='127.0.0.1',
    port=3306,
    user='root',
    password='wxh123456',
    database='test',
    charset='utf8mb4',
    cursorclass= pymysql.cursors.DictCursor
)
## 2、创建游标
# cursor = connection.cursor()
try:
    with connection.cursor() as cursor:
        print(cursor)
        ## 3、执行 SQL
        sql = "insert into user (name,userid) values (%s,%s)"
        count = cursor.execute(sql, args=('李四',2))  # 使用字典格式，冒号不是逗号
        print(count)
        connection.commit()
except Exception as e:
    print(e)
    ## 5、事务处理 - 回滚
    connection.rollback()
    print("事务处理失败，已回滚")
finally:
    connection.close()