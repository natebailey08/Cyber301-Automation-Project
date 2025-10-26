# Cyber301-Automation-Project

I used the Organizing Files chapter from the Automating boring stuff book. This is a simple script used to create backups of any files/folders. 

To run this program you need to import shutil and use the shutil.copytree command. It looks like this, 
shutil.copytree(h / '(The file that you want to make a copy of)', h / '(the name of the backup file)')

The only challenges that I had faced were the differences of how the files work on mac and windows. I am on mac, on windows they use backslashes for their files, (\), but i found out that the forward slashes (/) are compatible with all operating systems. 
