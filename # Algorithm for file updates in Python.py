# Algorithm for file updates in Python
import os.path

# 1. Define the files
allow_file = "allow_list.txt"
remove_file = "remove_list.txt"  # Now reading from a file

# 1b. Check if the main file exists before proceeding,
if not os.path.exists(allow_file):
    print(f"Error: The file '{allow_file}' does not exist.")
    exit()

# 2. Read the list of IPs to remove FROM A FILE
if os.path.exists(remove_file):
    with open(remove_file, "r") as file:
        remove_list = file.read().split()
else:
    print(f"Note: '{remove_file}' not found. No IPs to remove.")
    remove_list = []

# 3. Open and read the allow list file
with open(allow_file, "r") as file:
    ip_addresses_str = file.read()

# 4. Convert the string to a list
ip_addresses_list = ip_addresses_str.split()
print(f"Original list: {ip_addresses_list}")

# 5. Iterate and remove IPs
ips_removed = []
for element in remove_list:
    if element in ip_addresses_list:
        ip_addresses_list.remove(element)
        ips_removed.append(element)
        print(f"Removed: {element}")
    else:
        print(f"IP not found in list: {element}")

# 6. Convert the list back to a string (one IP per line)
updated_ip_string = "\n".join(ip_addresses_list)

# 7. Write the updated list back to the file
with open(allow_file, "w") as file:
    file.write(updated_ip_string)

print(f"\nUpdate complete. Removed IPs: {ips_removed}")
print(f"Final list: {ip_addresses_list}")
