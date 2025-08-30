import subprocess

url = r"https://images.pexels.com/photos/27372369/pexels-photo-27372369.jpeg?cs=srgb&dl=pexels-adria-masi-461420600-27372369.jpg&fm=jpg"
output_path = r"C:\\Users\\aidan\\Downloads\\pexels_image.jpg"  # Specify filename here

# Wrap the URL in double quotes and escape the '&' symbols in the URL properly
powershell_command = f'Invoke-WebRequest -Uri "{url}" -OutFile "{output_path}"'

# Ensure the command string is correctly passed to PowerShell
subprocess.run(["powershell", "-Command", powershell_command], shell=True)
