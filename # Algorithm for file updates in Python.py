# Algorithm for file updates in Python

"""" Project Descrption: 
Limit access to restricted content to specific IP addresses.
 The allowed IP addresses are listed in the allow_file.txt file, while the restricted IP addresses are listed in a separate remove file. 
 As a security professional, I created an algorithm to automate updating allow_file.txt and removing the IP addresses that should no longer have access."""

# 1. Define the files and IPs to remove
import_file = "allow_list.txt"
remove_list = ["192.168.0.10", "10.10.10.25"]

# 2. Open and read the allow list file
with open(import_file, "r") as file:
    # Read file and convert to string
    ip_addresses_str = file.read()

# 3. Convert the string to a list
ip_addresses_list = ip_addresses_str.split()
print(f"Original list: {ip_addresses_list}")

# 4. Iterate and remove IPs
ips_removed = []
for element in remove_list:
    if element in ip_addresses_list:
        ip_addresses_list.remove(element)
        ips_removed.append(element)
        print(f"Removed: {element}")
    else:
        print(f"IP not found in list: {element}")

# 5. Convert list back to string (one IP per line)
updated_ip_string = "\n".join(ip_addresses_list)

# 6. Write the updated list back to the file
with open(import_file, "w") as file:
    file.write(updated_ip_string)

print(f"\nUpdate complete. Removed IPs: {ips_removed}")
print(f"Final list written to file: {ip_addresses_list}")