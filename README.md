# useAPI_to_automate_file_upload
Project for lab. Script uses an API and automatically uploads files to be scanned by an AV (ClamScan)

I want to note that there are two things "wrong" with this script.

First, the API key is just listed with a place holder. In the original script I had hard coded the key. This is bad practice and insecure. I did that only because this was for a CTF challenge so security was not an issue. In a real application I woudl never hard code a key. 

Second, I have the certificate verification set to false. Same reasoning. In a real world scenario I would make sure to use proper validation. 
