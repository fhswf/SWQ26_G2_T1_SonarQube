import os
password = os.getenv('DB_PASSWORD')

from mysql.connector import connection
connection.MySQLConnection(host='localhost', user='sonarsource', password=password)


class MyClass(object):
    def __init__(self):
        self.message = 'Hello'

def myfunc(param):
    if param is None:
        print(param.test())  

    if param == None:
        print(param.test())  

    if param is not None:
        pass
    else:
        print(param.test())  

    if param != None:
        pass
    else:
        print(param.test())  


#adding something for commit