# useAPI_to_automate_file_upload
Project for lab. Script uses an API and automatically uploads files to be scanned by an AV (ClamScan)

I want to note that there are two things "wrong" with this script.

First, the API key is hard coded into the script. This is a bad idea. Normally I would set the API key as an environment variable and use that. I did it this way here because I was working in a vitual environment and it was part of a CTF, so I was working quick and dirty. There was no need to take the extra steps.

Second, I have the certificate verification set to false. Same reasoning. In a real world scenario I would make sure to use proper validation. 
