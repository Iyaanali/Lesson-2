#Shutdown
s = input("Do you want to shutdown the computer? (yes/no): ")
if s.lower() == "yes":
    import os
    os.system("shutdown /s /t 1")
    