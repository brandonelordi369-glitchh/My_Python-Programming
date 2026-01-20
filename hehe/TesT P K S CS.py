import mysql.connector

# Establish database connection
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Im%d@D98#3",
    database="parking",
    ssl_disabled=True
)
mycursor = mydb.cursor()

# Function to add parking record
def add_parking_record():
    try:
        pid = int(input("Enter Parking ID: "))
        pname = input("Enter Parking Name: ")
        level = input("Enter Parking Level: ")
        freespace = input("Is there free space? (YES/NO): ")
        vehicleno = input("Enter Vehicle Number: ")
        days = int(input("Enter Number of Days for Parking: "))

        payment = days * 20
        sql = "INSERT INTO parkmaster (pid, pname, level, freespace, vehicleno, days, payment) VALUES (%s, %s, %s, %s, %s, %s, %s)"
        values = (pid, pname, level, freespace, vehicleno, days, payment)

        mycursor.execute(sql, values)
        mydb.commit()
        print("Parking record added successfully!")
    except Exception as e:
        print(f"Error: {e}")

# Function to view parking records
def view_parking_records():
    try:
        print("1. View by Parking ID")
        print("2. View by Parking Name")
        print("3. View All Records")
        choice = int(input("Enter your choice: "))

        if choice == 1:
            pid = int(input("Enter Parking ID: "))
            sql = "SELECT * FROM parkmaster WHERE pid = %s"
            mycursor.execute(sql, (pid,))
        elif choice == 2:
            pname = input("Enter Parking Name: ")
            sql = "SELECT * FROM parkmaster WHERE pname = %s"
            mycursor.execute(sql, (pname,))
        elif choice == 3:
            sql = "SELECT * FROM parkmaster"
            mycursor.execute(sql)
        else:
            print("Invalid choice!")
            return

        records = mycursor.fetchall()
        if records:
            for record in records:
                print(record)
        else:
            print("No records found.")
    except Exception as e:
        print(f"Error: {e}")

# Function to add vehicle details
def add_vehicle_details():
    try:
        vid = int(input("Enter Vehicle ID: "))
        vname = input("Enter Vehicle Name/Model: ")
        year = input("Enter Purchase Date (YYYY-MM-DD): ")

        sql = "INSERT INTO vehicle (vid, vname, purchase_date) VALUES (%s, %s, %s)"
        values = (vid, vname, year)

        mycursor.execute(sql, values)
        mydb.commit()
        print("Vehicle details added successfully!")
    except Exception as e:
        print(f"Error: {e}")

# Function to view vehicle details
def view_vehicle_details():
    try:
        vid = int(input("Enter Vehicle ID: "))
        sql = """SELECT parkmaster.pid, parkmaster.pname, vehicle.vid, vehicle.vname, vehicle.purchase_date 
                 FROM parkmaster 
                 INNER JOIN vehicle ON parkmaster.pid = vehicle.vid 
                 WHERE vehicle.vid = %s"""
        mycursor.execute(sql, (vid,))
        records = mycursor.fetchall()

        if records:
            for record in records:
                print(record)
        else:
            print("No details found for the given Vehicle ID.")
    except Exception as e:
        print(f"Error: {e}")

# Function to remove a vehicle record
def remove_vehicle_record():
    try:
        vid = int(input("Enter Vehicle ID to remove: "))
        sql = "DELETE FROM vehicle WHERE vid = %s"
        mycursor.execute(sql, (vid,))
        mydb.commit()
        print("Vehicle record removed successfully!")
    except Exception as e:
        print(f"Error: {e}")

# Main menu
def menu():
    while True:
        print("\n--- Parking Management System ---")
        print("1. Add Parking Record")
        print("2. View Parking Records")
        print("3. Add Vehicle Details")
        print("4. View Vehicle Details")
        print("5. Remove Vehicle Record")
        print("6. Exit")
        choice = int(input("Enter your choice: "))

        if choice == 1:
            add_parking_record()
        elif choice == 2:
            view_parking_records()
        elif choice == 3:
            add_vehicle_details()
        elif choice == 4:
            view_vehicle_details()
        elif choice == 5:
            remove_vehicle_record()
        elif choice == 6:
            print("Exiting the program. Goodbye!")
            break
        else:
            print("Invalid choice! Please try again.")

# Run the program
menu()
