import os
import requests

#set variables including API key rather than cut and pasting long string into body of code 
api_url = "https://clamav-ui.com/api/v1/scan"
api_key = "eyJhbGciOiJIUzUxMiIsInR5cCI6IkpXVCJ9.eyJpcCI6IjE3Mi4xNy4wLjE3NSIsImhvc3RuYW1lIjoiY2xhbWF2LXVpLmNvbSIsImlhdCI6MTc2MTE3NDA1NiwiZXhwIjoxNzYxMTc3NjU2LCJpc3MiOiJDbGFtQVYifQ.iumntwzsDA1_9rBjkgUw4sGB13ty9v0Bz2C130bvUnoocT1Psn-50buNazHtFmbWWQ5OpR_Pe9EqQQpwS3x03g"
directory = "/home/bruce/Desktop/suspicious-files"
log_file = "upload_log.txt"

# add API key as header
headers = {
    "Authorization": f"Bearer {api_key}"
}
#iterate through the files in suspicious-files directory 
for filename in os.listdir(directory):
    file_path = os.path.join(directory, filename)

    if os.path.isfile(file_path):
        print(f"Uploading {filename}...")

        with open(file_path, "rb") as f:
            files = {"file": (filename, f)}
            try:
                response = requests.post(api_url, headers=headers, files=files, verify=False)  #use verify=false in place of --insecure
                response.raise_for_status()  # raise error for items that are not files
                result = f"Uploaded {filename}: {response.status_code} - {response.text}"
            except requests.exceptions.RequestException as e:   # note any files that fail to upload
                result = f"Failed to upload {filename}: {e}"

            print(result)
            #create log to make search for infected file easier, possibly use grep to search file for 'infected=True'
            with open(log_file, "a") as log:
                log.write(result + "\n")

# End log
with open(log_file, "a") as log:
    log.write("Upload finished\n")