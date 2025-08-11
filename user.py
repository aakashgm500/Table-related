import csv
import sqlite3



def create_connection():
    try:
        con = sqlite3.connect("users.sqlite3")
        return con
    except Exception as e:
        print(e)


INPUT_STRING = """
Enter the option:
      1. CREATE TABLE
      2. DUMP users from csv INTO users TABLE   
      3. ADD new user INTO users TABLE
      4. QUERY all users from TABLE
      5. QUERY user by id from TABLE
      6. QUERY specified no. of records from TABLE
      7. DELETE all users
      8. DELETE user by id
      9. UPDATE user
      10. Press any key to EXIT
"""

def create_table(con):
    CREATE_USERS_TABLE_QUERY = """
        CREATE TABLE IF NOT EXISTS users(
             id INTEGER PRIMARY KEY AUTOINCREMENT,
             first_name CHAR(255) NOT NULL,
             last_name CHAR(255) NOT NULL,
             company_name CHAR(255) NOT NULL,
             address CHAR(255) NOT NULL,
             city CHAR(255) NOT NULL,
             county CHAR(255) NOT NULL,
             state CHAR(255) NOT NULL,
             zip REAL NOT NULL,
             phone1 CHAR(255) NOT NULL,
             phone2 CHAR(255),
             eamil CHAR(255) NOT NULL,
             web text

        );


    """
    cur = con.cursor()
    cur.execute(CREATE_USERS_TABLE_QUERY)
    print("Users table was created successfully")

def read_csv():
    users = []
    with open("sample_users.csv") as f:
        data = csv.reader(f) #gives iterator of list
        for user in data:
            users.append(tuple(user))
    return users[1:]  

def insert_users(con, users):
    user_add_query = """
            INSERT INTO users(
            first_name,
            last_name,
            company_name,
            address,
            city,
            county,
            state,
            zip,
            phone1,
            phone2,
            eamil,
            web)
            VALUES(?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?);
    """    
    cur = con.cursor()
    cur.executemany(user_add_query, users)
    con.commit()
    print(f"{len(users)} users were imported successfully.")

COLUMNS = (
     "first_name",
     "last_name",
     "company_name",
     "address",
     "city",
     "county",
     "state",
     "zip",
     "phone1",
     "phone2",
     "email",
     "web"
)

def select_users(con, no_of_records=None):
    cur = con.cursor()
    if no_of_records:
        users = cur.execute(f"SELECT * from users LIMIT ?;", (no_of_records,)) #gives iterator of tuple
    else:
        users = cur.execute("SELECT * from users;")
    for user in users:
        print(user)  

def select_users_by_id(con, user_id):
    cur = con.cursor()
    users = cur.execute("SELECT * from users where id = ?;", (user_id,))
    for user in users:
        print(user)

def delete_users(con):
    cur = con.cursor()
    cur.execute("DELETE from users;")
    con.commit()
    print("All users were deleted successfully.")

def delete_user_by_id(con, user_id):
    cur = con.cursor()
    cur.execute("DELETE from users where id = ?;", (user_id,))
    con.commit()
    print(f"User with id [{user_id}] was successfully deleted.")

def update_user_by_id(con,user_id,column_name,column_value):
    cur = con.cursor()
    cur.execute(f"UPDATE users SET {column_name} = ? where id = ?;", (column_value, user_id)) #it is already tuple so no camma at last
    con.commit()
    print(f"[{column_name}] was updated with value [{column_value}] of user with id [{user_id}]") 


def main():
    con = create_connection()
    user_input = input(INPUT_STRING)
    if user_input == "1":
        create_table(con)
    elif user_input == "2":
        users = read_csv()
        insert_users(con, users)
    elif user_input == "3":
        user_data = []
        for column in COLUMNS:
            column_value = input(f"Enter the value for {column}: ")
            user_data.append(column_value)
        print(user_data)    
        insert_users(con,[tuple(user_data)])
    elif user_input == "4":
        select_users(con)

    elif user_input == "5":
        user_id = input("Enter the user id:")
        select_users_by_id(con,user_id)   
    elif user_input == "6":
        no_of_records = input("Enter the no_of_records: ")
        if no_of_records.isnumeric():
            select_users(con, no_of_records)
    elif user_input == "7":
        confirmation = input("Are you sure you want to delete all users?(y/n): ")
        if confirmation == "y":
            delete_users(con)    
    elif user_input == "8":
        user_id = input("Enter the user id: ")  
        delete_user_by_id(con, user_id)
    elif user_input == "9":
        user_id = input("Enter the user id")
        if user_id.isnumeric():
            column_name = input(f"Enter the column you want to edit. Please make sure column is with in {COLUMNS}") 
            if column_name in COLUMNS:
                column_value = input(f"Enter the value of {column_name}: ")   
                update_user_by_id(con,user_id,column_name, column_value)

    else:
        exit()


    
    



main()  #main function is at last because first it scan either function is defined or not then only it calls the function
        #if it is before any function then it cannot find the function while calling