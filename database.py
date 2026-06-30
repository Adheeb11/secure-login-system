import mysql.connector
from config import *

# ==========================
# Database Connection
# ==========================

try:

    connection = mysql.connector.connect(

        host=DB_HOST,

        user=DB_USER,

        password=DB_PASSWORD,

        database=DB_NAME

    )

    cursor = connection.cursor()

    print("Database Connected Successfully!")

except mysql.connector.Error as err:

    print("Database Connection Failed!")

    print(err)