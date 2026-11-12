import json

class CloudManager:
    def __init__(self):
        self.vms = {
            "vm01": {
                "status": "running",
                "cpu": 2,
                "memory": 4 
            },
            "vm02": {
                "status": "stopped",
                "cpu": 4,
                "memory": 8,
            }
        }
        
    def add_vm(self, vm_name, status, cpu, memory):
        try:
            self.vms[vm_name] = {
                "status": status,
                "cpu": cpu,
                "memory": memory
            }
            return True 
        except Exception:
            return False

    def upade_vm(self, vm_name, new_status):
        try:
            self.vms[vm_name]["status"] = new_status
            return True
        except KeyError:
            print("Status not updated")
            return False

    def get_vm(self, vm_name):
        try:
            return self.vms[vm_name]
        except KeyError:
            print("vm doesnt exist")
            return None

    def save_inventory(self, filename):
        try:
            with open(filename, "w") as file:
                json.dump(self.vms, file, indent=4)
                return True 
        except OSError:
            print("file not found")
            return False

manager = CloudManager()

print("--- Test 1: Fetching Existing VM ---")
vm_data = manager.get_vm("vm01")
print(f"Result for vm01: {vm_data}\n")

print("--- Test 2: Fetching Missing VM (EAFP Check) ---")
fake_data = manager.get_vm("vm999")
print(f"Result for vm999: {fake_data}\n")

print("--- Test 3: Adding New VM ---")
created = manager.add_vm("vm03", "provisioning", 8, 16)
print(f"Was vm03 created successfully? {created}")
print(f"New VM Verification: {manager.get_vm('vm03')}\n")

print("--- Test 4: Updating VM Status ---")
updated = manager.upade_vm("vm02", "running")
print(f"Was vm02 updated? {updated}")
print(f"Updated Verification: {manager.get_vm('vm02')}\n")

print("--- Test 5: Saving Inventory to JSON File ---")
saved = manager.save_inventory("cloud_inventory.json")
print(f"Was the inventory saved down to disk? {saved}")
