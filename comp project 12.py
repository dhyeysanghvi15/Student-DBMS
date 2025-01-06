import csv
def choice1_1():
    stu_general=open("studentgeneralinformation.csv",'w',newline='')
    genwriter=csv.writer(stu_general)
    genwriter.writerow(['NAME','GRADE','DIVISION','ROLL NUMBER','ADMISSION NUMBER'])
    n1=int(input("Enter how many Student's General Information you want to add:"))
    for i in range(n1):
        name=input("Enter the Name of the Student:")
        grade=int(input("Enter the Grade of the Student:"))
        division=input("Enter the Division of the Student:")
        roll_no=int(input("Enter the Student's Roll Number:"))
        adm_no=int(input("Enter the Student's Admission Number:"))
        stugen=[name,grade,division,roll_no,adm_no]
        genwriter.writerow(stugen)
    stu_general.close()
def choice1_2():
    stu_subject=open("studentsubjectinformation.csv",'w',newline='')
    subwriter=csv.writer(stu_subject)
    subwriter.writerow(['NAME','GRADE','STREAM','OPTIONAL SUBJECT 1','OPTIONAL SUBJECT 2'])
    n2=int(input("Enter how many Student's Subject Information you want to add:"))
    for i in range(n2):
        name=input("Enter the Name of the Student:")
        grade=int(input("Enter the Grade of the Student:"))
        stream=input("Enter the Stream of the Student:")
        opt1=input("Enter the Student's First Optional Subject:")
        opt2=input("Enter the Student's Second Optional Subject:")
        stusub=[name,grade,stream,opt1,opt2]
        subwriter.writerow(stusub)
    stu_subject.close()
def choice1_3():
    stu_mark=open("studentmarkinformation.csv",'w',newline='')
    markwriter=csv.writer(stu_mark)
    markwriter.writerow(['NAME','ENGLISH','SUBJECT1','SUBJECT2','OPTIONAL1','OPTIONAL2','AVERAGE'])
    n3=int(input("Enter how many Student's Mark Details you want to add:"))
    print("All Marks are to be entered out of 100")
    for i in range(n3):
        name=input("Enter the Name of the Student:")
        eng=int(input("Enter the Student's English Marks:"))
        sub1=int(input("Enter the Student's First Main Subject Marks:"))
        sub2=int(input("Enter the Student's Second Main Subject Marks:"))
        opt1=int(input("Enter the Student's First Optional Subject Marks:"))
        opt2=int(input("Enter the Student's Second Optional Subject Marks:"))
        avg=(eng+sub1+sub2+opt1+opt2)/5
        stumark=[name,eng,sub1,sub2,opt1,opt2,avg]
        markwriter.writerow(stumark)
    stu_mark.close()
def choice1_4():
    stu_parent=open("studentparentinformation.csv",'w',newline='')
    parentwriter=csv.writer(stu_parent)
    parentwriter.writerow(['NAME',"FATHERS'S NAME","MOTHER'S NAME",'FATHER MOBILE','MOTHER MOBILE'])
    n4=int(input("Enter how many Student's Parent Information you want to add:"))
    for i in range(n4):
        name=input("Enter the Student's Name:")
        fathname=input("Enter the Student's Father's Name:")
        mothname=input("Enter the Student's Mother's Name:")
        fathmo=int(input("Enter the Student's Father's Mobile Number:"))
        mothmo=int(input("Enter the Student's Mother's Mobile Number:"))
        stupar=[name,fathname,mothname,fathmo,mothmo]
        parentwriter.writerow(stupar)
    stu_parent.close()
def choice2_1():
    lst=[]
    print("******************************** STUDENT GENERAL INFORMATION ********************************")
    print("--------------------------------------------------------------------------------------------------")
    stu_general1=open('studentgeneralinformation.csv','r')
    stugenreader=csv.reader(stu_general1)
    for i in stugenreader:
        lst=i
        print("%20s"%lst[0],'%7s'%lst[1],"%10s"%lst[2],"%14s"%lst[3],"%20s"%lst[4])
        print("--------------------------------------------------------------------------------------------------")
    stu_general1.close() 
def choice2_2():
    lst=[]
    print("*********************************** STUDENT SUBJECT INFORMATION **********************************")
    print("--------------------------------------------------------------------------------------------------")
    stu_subject1=open('studentsubjectinformation.csv','r')
    stusubreader=csv.reader(stu_subject1)
    for i in stusubreader:
        lst=i
        print("%20s"%lst[0],'%7s'%lst[1],'%10s'%lst[2],'%20s'%lst[3],'%20s'%lst[4])
        print("--------------------------------------------------------------------------------------------------")
    stu_subject1.close()
def choice2_3():
    lst=[]
    print("********************************* STUDENT MARK DETAILS *********************************")
    print("--------------------------------------------------------------------------------------------------")
    stu_mark1=open('studentmarkinformation.csv','r')
    stumarkreader=csv.reader(stu_mark1)
    for i in stumarkreader:
        lst=i
        print("%20s"%lst[0],'%9s'%lst[1],'%10s'%lst[2],'%10s'%lst[3],'%11s'%lst[4],'%11s'%lst[5],'%9s'%lst[6])
        print("--------------------------------------------------------------------------------------------------")
    stu_mark1.close()
def choice2_4():
    lst=[]
    print("********************************* STUDENT PARENT INFORMATION *********************************")
    print("--------------------------------------------------------------------------------------------------")
    stu_parent1=open('studentparentinformation.csv','r')
    stuparreader=csv.reader(stu_parent1)
    for i in stuparreader:
        lst=i
        print('%15s'%lst[0],'%15s'%lst[1],'%15s'%lst[2],'%15s'%lst[3],'%10s'%lst[4])
        print("--------------------------------------------------------------------------------------------------")
    stu_parent1.close()
def choice3_1():
    stu_general2=open('studentgeneralinformation.csv','r')
    stugenreader2=csv.reader(stu_general2)
    pos=0
    ns=input("Enter the Name of Student whose General Information is to be Searched:")
    for i in stugenreader2:
        if i[0]==ns:
            print("RECORD FOUND")
            pos=i
            print("Grade of Student:",i[1])
            print("Division of Student:",i[2])
            print("Roll Number of Student:",i[3])
            print("Admission Number of Student:",i[4])
        else:
            continue
    if pos==0:
        print("Record Not Found")
    stu_general2.close()
def choice3_2():
    stu_subject2=open('studentsubjectinformation.csv','r')
    stusubreader2=csv.reader(stu_subject2)
    pos=0
    ns=input("Enter the Name of the Student whose Subject Information is to be Searched:")
    for i in stusubreader2:
        if i[0]==ns:
            print("RECORD FOUND")
            pos=i
            print("Grade of Student is:",i[1])
            print("Stream of Subject is:",i[2])
            print("Optional Subject 1 is:",i[3])
            print("Optional Subject 2 is:",i[4])
        else:
            continue
    if pos==0:
        print("Record Not Found")
    stu_subject2.close()
def choice3_3():
    stu_mark2=open('studentmarkinformation.csv','r')
    stumarkreader2=csv.reader(stu_mark2)
    pos=0
    ns=input("Enter the Nme of the Student whose Mark Details is to be Searched:")
    for i in stumarkreader2:
        if i[0]==ns:
            print("RECORD FOUND")
            pos=i
            print("Marks scored in English:",i[1])
            print("Marks scored in First Main Subject:",i[2])
            print("Marks scored in Second Main Subject:",i[3])
            print("Marks scored in First Optional Subject:",i[4])
            print("Marks scored in Second Optional Subject:",i[5])
            print("Average of the Student:",i[6])
        else:
            continue
    if pos==0:
        print("Record Not Found")
    stu_mark2.close()
def choice3_4():
    stu_parent2=open('studentparentinformation.csv','r')
    stuparreader2=csv.reader(stu_parent2)
    pos=0
    ns=input("Enter the Name of the Student whose Parent Information is to be Searched:")
    for i in stuparreader2:
        if i[0]==ns:
            print("RECORD FOUND")
            pos=i
            print("Father's Name is:",i[1])
            print("Mother's NAme is:",i[2])
            print("Father's Mobile Number is:",i[3])
            print("Mother's Mobile Number is:",i[4])
        else:
            continue
    if pos==0:
        print("Record Not Found")
    stu_parent2.close()
def choice4_1():
    stugen_updated=[]
    stu_general3=open('studentgeneralinformation.csv','r')
    stugenreader3=csv.reader(stu_general3)
    stu_admno=input("Enter the addmission number of the student whose record is to be deleated")
    for row in stugenreader3:
        if row[4]!=stu_admno:
            stugen_updated.append(row)
    print(stugen_updated)
    stu_general3.close()
    stu_general4=open("studentgeneralinformation.csv",'w',newline='')
    genwriter2=csv.writer(stu_general4)
    genwriter2.writerows(stugen_updated)
    stu_general4.close()
def choice4_2():
    stusub_updated=[]
    stu_subject3=open("studentsubjectinformation.csv",'r')
    stusubreader3=csv.reader(stu_subject3)
    stu_name=input("Enter the Name of the student whose record is to be deleated")
    for row in stusubreader3:
        if row[0]!=stu_name:
            stusub_updated.append(row)
    print(stusub_updated)
    stu_subject3.close()
    stu_subject4=open("studentgeneralinformation.csv",'w',newline='')
    subwriter2=csv.writer(stu_subject4)
    subwriter2.writerows(stusub_updated)
    stu_subject4.close()

def choice4_3():
    stumarks_updated=[]
    stu_mark3=open("studentmarkinformation.csv",'r')
    stumarkreader3=csv.reader(stu_mark3)
    stu_name2=input("Enter the name of the student whose record is to be deleated")
    for row in stumarkreader3:
        if row[0]!=stu_name2:
            stumarks_updated.append(row)
    print(stumarks_updated)
    stu_mark3.close()
    stu_mark4=open("studentmarkinformation.csv",'w',newline='')
    markwriter2=csv.writer(stu_mark4)
    markwriter2.writerows(stumarks_updated)
    stu_mark4.close()

def choice4_4():
    stuparent_updated=[]
    stu_parent3=open('studentparentinformation.csv','r')
    stuparentreader3=csv.reader(stu_parent3)
    stu_name=input("Enter the name of the student whose record is to be deleated")
    for row in stuparentreader3:
        if row[0]!=stu_name:
            stuparent_updated.append(row)
    print(stuparent_updated)
    stu_parent3.close()
    stu_parent4=open("studentparentinformation.csv",'w',newline='')
    parentwriter2=csv.writer(stu_parent4)
    parentwriter2.writerows(stuparent_updated)
    stu_parent4.close()


while True:
    print()
    print("********************************************** MAIN MENU **********************************************")
    print("1. Add Student Data")
    print("2. Display Student Data")
    print("3. Search Student Data")
    print("4. Delete Student Data")
    print("0. Close Program")
    choice=int(input("Enter your Choice:"))
    if choice==1:
        print()
        print("************************************* ADDING INFORMATION MENU *************************************")
        print("1. Add Student General Information")
        print("2. Add Student Subject Information")
        print("3. Add Student Marks Details")
        print("4. Add Student Parent Information")
        print("0. Return to Main Menu")
        choice_1=int(input("Enter your Choice:"))
        if choice_1==1:
            print()
            choice1_1()
        if choice_1==2:
            print()
            choice1_2()
        if choice_1==3:
            print()
            choice1_3()
        if choice_1==4:
            print()
            choice1_4()
        if choice_1==0:
            continue
    if choice==2:
        print()
        print(" ************************************ DISPLAYING INFORMATION MENU ************************************")
        print("1. Display Student General Information")
        print("2. Display Student Subject Information")
        print("3. Display Student Mark Details")
        print("4. Display Student Parent Information")
        print("0. Return to Main Menu")
        choice_2=int(input("Enter your choice:"))
        if choice_2==1:
            print()
            choice2_1()
        if choice_2==2:
            print()
            choice2_2()
        if choice_2==3:
            print()
            choice2_3()
        if choice_2==4:
            print()
            choice2_4()
        if choice_2==0:
            continue
    if choice==3:
        print()
        print("********************************* SEARCHING INFORMATION MENU *********************************")
        print("1. Search Student General Information")
        print("2. Search Student Subject Information")
        print("3. Search Student Mark Details")
        print("4. Search Student Parent Information")
        print("0. Return to Main Menu")
        choice_3=int(input("Please enter your Choice:"))
        if choice_3==1:
            print()
            choice3_1()
        if choice_3==2:
            print()
            choice3_2()
        if choice_3==3:
            print()
            choice3_3()
        if choice_3==4:
            print()
            choice3_4()
        if choice_3==0:
            continue
    if choice == 4:
            print()
            print("************************************* DELETING INFORMATION MENU *************************************")
            print("1. Delete Student General Information")
            print("2. Delete Student Subject Information")
            print("3. Delete Student Marks Details")
            print("4. Delete Student Parent Information")
            print("0. Return to Main Menu")
            choice_4 = int(input("Enter your Choice:"))
            if choice_4==1:
                print()
                choice4_1()
            if choice_4==2:
                print()
                choice4_2()
            if choice_4==3:
                print()
                choice4_3()
            if choice_4==4:
                print()
                choice4_4()
            if choice_4==0:
                continue
    if choice == 0:
        break
    
