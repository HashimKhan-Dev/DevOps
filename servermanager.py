import json

class ServerManager:
    def __init__(self):
        self.servers = {
            "web01": {"status": "online", "ip": "10.0.0.1"},
            "web02": {"status": "offline", "ip": "10.0.0.2"},
            "db01": {"status": "online", "ip": "10.0.0.3"}
        }

    def update_status(self, server_name, new_status):
        try:
            self.servers[server_name]["status"] = new_status
            return True
        except KeyError:
            print(f"Error: '{server_name}' is missing from inventory.")
            return False

    def save_servers(self, filename):
        try:
            with open(filename, "w") as file:
                json.dump(self.servers, file, indent=4)
            return True
        except IOError:
            print(f"Error: Could not save data to '{filename}'.")
            return False

    def get_server(self, server_name):
        try:
            return self.servers[server_name]
        except KeyError:
            print(f"Error: '{server_name}' not found.")
            return None

manager = ServerManager()

print("--- 1. Testing Retrieve Details ---")
web01_details = manager.get_server("web01")
print(f"Found web01: {web01_details}")

fake_details = manager.get_server("invalid_name")
print(f"Found invalid_name: {fake_details}")


print("\n--- 2. Testing Update Status ---")
manager.update_status("web01", "offline")
print(f"Updated web01 details: {manager.get_server('web01')}")


print("\n--- 3. Testing Save to JSON ---")
if manager.save_servers("final_servers.json"):
    print("Success: Inventory saved to final_servers.json")
