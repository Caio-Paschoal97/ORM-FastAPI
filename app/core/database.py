from peewee import MySQLDatabase

db = MySQLDatabase(
    'openFinance',
    user='root',
    password='root',
    host='localhost',
    port=3306
)