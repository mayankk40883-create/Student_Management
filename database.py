# Import the MySQL connector
import mysql.connector


# Create a function to connect to the database
def get_connection():

    # Connect to the MySQL database
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
          
        password="NewPassword123",
        database=" hospital_management;"
    )

    # Return the database connection
    return connection