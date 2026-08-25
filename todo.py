tasks = []


def add():  
    task = input("Add task: ")
    tasks.append(task)

def show():  
    for i, t in enumerate(tasks, 1): 
        print(i, t)

while True: 
    print("1.Add 2.Show 3.Exit")
    try:  
        c = int(input("Choose: "))
        if c == 1:  # if/else
            add()
        elif c == 2:
            show()
        elif c == 3:
            break
        else:
            print("1-3 only")

    except ValueError:  
        print("Enter a number")