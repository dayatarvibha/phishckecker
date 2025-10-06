import os


print ("1 Run server")
print ("2 makemigrations")
print ("3 migrate")

a = int(input('enter choise : '))

if a == 1:
    os.system(f"python manage.py runserver 2005")
  
            

elif a==2:
    os.system("python manage.py makemigrations")
elif a==3:
    os.system("python manage.py migrate")
else :
    print("invalid")
    
