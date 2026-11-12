import json

class DatabaseConnectionManager:
    def __init__(self):
        self.databases = {
            "main_db" : {
                "status" : "connected",
                "host" : "192.168.1.10",
                "port" : 5432
            },
            "backup_db" : {
                "status": "disconnected",
                "host" : "192.168.1.20",
                "port" : 5432 
            }
        }

    def add_database(self, db_name, status, host, port):
        try:
            if db_name in self.databases:
                print(f" Rejected: Database '{db_name}' already exists.")
                return False
                
            if not isinstance(port, int):
                print(f" Rejected: Port must be an integer (got {type(port).__name__}).")
                return False
                
            if not (1 <= port <= 65535):
                print(f" Rejected: Port {port} is out of bounds (1-65535).")
                return False

            self.databases[db_name] = {
                "status": status,
                "host": host,
                "port": port
            }
            return True
        except Exception as e:
            print(f" Unexpected system error: {e}")
            return False

    def update_connection(self, db_name, new_status):
        try:    
            self.databases[db_name]["status"] = new_status
            return True
        except KeyError:
            print("Connection not updated: Database not found.")
            return False

    def get_database(self, db_name):
        try:
            return self.databases[db_name]
        except KeyError:
            raise KeyError(f"Database '{db_name}' does not exist.")

    def save_inventory(self, filename="database_inventory.json"):
        try:
            with open(filename, "w") as file:
                json.dump(self.databases, file, indent=4)
            print(f"\n Inventory successfully saved to {filename}!")
            return True
        except Exception as e:
            print(f"Failed to save inventory: {e}")
            return False

manager = DatabaseConnectionManager()

print("______ Test 1: Improved add_database Checks _____")
print("\nCase A: Adding a valid new database...")
success1 = manager.add_database("test_db", "connected", "192.168.1.30", 3306)
print(f"Result: {success1}")

print("\nCase B: Attempting to duplicate 'test_db'...")
success2 = manager.add_database("test_db", "connected", "192.168.1.30", 3306)
print(f"Result: {success2}")

print("\nCase C: Passing port as a string...")
success3 = manager.add_database("dev_db", "connected", "192.168.1.40", "8080")
print(f"Result: {success3}")

print("\nCase D: Passing a port number that is too high...")
success4 = manager.add_database("prod_db", "connected", "192.168.1.50", 99999)
print(f"Result: {success4}")

print("\n______ Test 2: Update backup_db _______")
manager.update_connection("backup_db", "connected")
print("backup_db updated.")

print("\n______ Test 3: Retrieve Data ______")
db_data = manager.get_database("main_db")
print("Retrieved main_db:", db_data)

print("\n______ Test 4: Practice EAFP with missing_db ______")
try:
    missing_data = manager.get_database("missing_db")
    print(missing_data)
except KeyError as error:
    print(f"Caught expected EAFP error: {error}")

print("\n______ Test 5: Save All Databases ______")
manager.save_inventory()
