# PROJECT- CRUD operations

from pathlib import Path
import os # Operating system
def readfileandfolder():
        try:
            p=Path('')
            items=list(p.rglob('*'))
            for index,file in enumerate(items):
                print(f"{index+1} = {file}")
        except Exception as e:
            print(e)

# 1------------------------------
def create_file():
    try:
        readfileandfolder()
        file_name=input("enter name of your file")
        # message=input("enter the text")
        p=Path(file_name)
        if p.exists():
            print("file already exists")
        else:
            with open(file_name,'w') as file:
                content=input("enter your file content")
                file.write(content)
                # file.write(f"{message}")
                print("file created successfully")
                file.close()
    except Exception as e:
        print(e)

# 2--------------------------
def read_file():
    try:
        readfileandfolder()
        file_name=input("enter name of your file")
        p=Path(file_name)
        if p.exists():
            with open(file_name,'r') as file:
                print(file.read())
        else:
            print("file does not exist")
    except Exception as e:
        print(e)

# 3-----------------------------
def update_file():
    try:
        readfileandfolder()
        file_name=input("enter name of your file")
       
        p=Path(file_name)
        if p.exists():
            print("press 1 to overwrite the content")
            print("press 2 to append the content")
            a=int(input("enter your choice:"))
            if a==1:
                with open(file_name,'w') as file:
                    content=input("enter the content")
                    print(file.write(content))
            elif a==2:
                 with open(file_name,'a') as file:
                    content=input("enter the content")
                    print(file.write())
            else:
                print("invalid input")
        else:
            print("file does not exist")
    except Exception as e:
        print(e)

# 4------------------------------
def delete_file():
    try:
        readfileandfolder()
        file_name=input("enter name of your file")
        p=Path(file_name)
        if p.exists():
            os.remove(p)                 # os is removing psth of thie file completely from the system
            print("file deleted")
        else:
            print("file  not exist")

    except Exception as e:
        print(e)

# 5----------------------------
def rename_file():
    try:
        readfileandfolder()
        file_name=input("enter name of your file")
        p=Path(file_name)
        if p.exists():
            new_file_name=input("enter new name of your file")  
            p.rename(new_file_name)    # os is removing psth of thie file completely from the system
            print("file renamed")
        else:
            print("file  not exist")

    except Exception as e:
        print(e)


# 6---------------------------------
def create_folder():
    readfileandfolder()
    folder_name= input("enter the name of folder")
    p=Path(folder_name)
    if p.exists():
        print("FOLDER ALREADY EXIST")
    else:
        p.mkdir()
        print("FOLDER CREATED")


# 7----------------------------------
def delete_folder():
    readfileandfolder()
    folder_name= input("enter the name of folder")
    p=Path(folder_name)
    if p.exists():
        p.rmdir()
        print("FOLDER DELETED")
    else:
        print("FOLDER NOT EXIST")

def create_file_in_folder():
    file_name= input("enter file name")
    folder_name= input("enter folder name")
    p=Path(folder_name/file_name)

    if p.exists():
        print("file exist")
    else:
        with open(file_name,'w') as file:
            file.write("file created")
            print("done")

while True:
    print("press 1 for creating a file ")
    print("press 2 for reading a file ")
    print("press 3 for updating a file ")
    print("press 4 for deleting a file ")
    print("press 5 for renaming a file ")
    print("press 6 for creating a folder ")
    print("press 7 for deleting a folder ")
    print("press 0 for exiting a file ")

    option= int(input("enter your choice "))

    if option==1:
        create_file()
    
    elif option==2:
        read_file()

    elif option==3:
        update_file()
    
    elif option==4:
        delete_file()
    
    elif option==5:
        rename_file()

    elif option==6:
        create_folder()

    elif option==7:
        delete_folder()
    elif option==8:
        create_file_in_folder()
        

    elif option==0:
        break