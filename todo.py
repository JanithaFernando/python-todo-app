to_do=["Clean Home"]
while(True):
    print("To-Do List")
    print("1.Show")
    print("2.Add")
    print("3.Edit")
    print("4.Delete")
    print("5.Exit")
    selection=int(input("Select Operation(enter number):"))
    if selection==1:
        print(to_do)
    elif selection==2:
        task=input("Enter Task:")
        to_do.append(task)
    elif selection==3:
        edit_task_num=int(input("Enter task number,need to be edited:"))
        edit_task=input("Change Task:")
        to_do[edit_task_num]=edit_task
    elif selection==4:
        del_task_num=int(input("Enter task number,need to be removed:"))
        del to_do[del_task_num]
    elif selection==5:
        break    
    else:
        print("Please enter valid operation")
print("You Are Exit")     