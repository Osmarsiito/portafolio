tasks = []

def save_task(filename='tasks.txt'):
    with open(filename,'w') as f:
        for task in tasks:
            status = '1' if task['completed'] else '0'
            f.write(f'{status}|{task['task']}')

def load_tasks_txt(filename="tasks.txt"):
    try:
        with open(filename, "r") as f:
            for line in f:
                status, task_text = line.strip().split("|")
                tasks.append({
                    "task": task_text,
                    "completed": True if status == "1" else False
                })
    except FileNotFoundError:
        
        pass

def new_task():
    answer = input('Hi, would you like to add a new task?(y/n): ').lower()
    if answer == 'y':
        task_text = (input('What would you like to add?: '))
        tasks.append({'task': task_text, 'completed':False})
        save_task()
        print (f'Task "{task_text}" added' )
    elif task_text == 'yes' or task_text == 'no':
        print('Please just insert a character!!!')
        return new_task()
    else:
        print('Come back with a new task!')
        return
new_task()

def list_task():
    if not tasks:
        print('No tasks, add 1 ')
        return
    print('Your tasks: ')
    for i, task in enumerate (tasks, start=1):
        status = 'Check' if task ['completed'] else 'X'
        print(f'{i}. [{status}] {task['task']}')
    print()

def complete_task():
    list_task()
    if not tasks:
        return
    try:
        task_num = int(input('Enter the number of the task to mark complete.'))
        if 1 <= task_num <= len(tasks):
            tasks[task_num - 1]['completed'] = True
            save_task()
            print(f'Task "{tasks[task_num - 1]['task']} marked as completed')
        else:
            print('Invalid task number')
    except ValueError:
        print('Please enter a valid number')
        
def delete_task():
    list_task()
    if not tasks:
        return
    try:
        task_num = int(input('Enter the number of the task you want to delete: '))
        if 1 <= len(tasks):
            removed = tasks.pop(task_num - 1)
            save_task()
            print(f'Task "{removed['task']} deleted.')
        else:
            print('Invalid task number')
    except ValueError:
        print('Please enter a valid number')

if __name__ == '__main__':
    load_tasks_txt()
    while True:
        print('1-. Add Task')
        print('2-. List Tasks')
        print('3-. Complete Task')
        print('4-. Delete Task')
        print('5-. Exit')
        choice = input('Choose an option: ')
        if choice == '1':
            new_task()
        elif choice == '2':
            list_task()
        elif choice == '3':
            complete_task()
        elif choice == '4':
            delete_task()
        elif choice == '5':
            print('Bye')
            break
        else:
            print('Please insert an option')
            
            