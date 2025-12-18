class Todolist:
   
    def __init__(self):
        self.tasks=[]
    def add_tasks(self,text):
      self.tasks.append({"text":text,"done": False})
    def complete(self,idx):
        if 0<=idx<len(self.tasks):
          self.tasks[idx]["done"]=True
        else:
          print("არასწორი ინდექსი")
    def show(self):
        print("========დავალებები========")
        for i,task in enumerate(self.tasks):
            status="✓" if task["done"] else " "
            print(f"{i}. [{status}] {task['text']}")
        print("=========================")
    ## ფაილში შენახვა
    def save(self):
       with open("todo.txt","w", encoding="utf-8") as f:
          for task in self.tasks:
             line=f"{task['text']}|{task['done']}\n"
             f.write(line)
    ## ფაილიდან ჩატვირთვა
    def load(self):
        try:
          with open("todo.txt","r", encoding="utf-8") as f:
            self.tasks=[]
            for line in f:
                text,done=line.strip().split("|")
                self.tasks.append({"text":text,"done": done=="True"})
        except FileNotFoundError:
          print("todo.txt ფაილი არ მოიძებნა. ახალი სია შეიქმნა.")


todo = Todolist()

todo.add_tasks("Python-ის გაცნობა")
todo.add_tasks("სავარჯიშო")
todo.add_tasks("c++ სწავლა")
todo.add_tasks("მეგობრებთან შეხვედრა")
todo.add_tasks("წიგნის კითხვა")
todo.add_tasks("ვარჯიში")
todo.show()

todo.complete(1)
todo.complete(0)  

todo.show()
todo.complete(2)
todo.complete(3) 
todo.show()
todo.complete(4)
todo.complete(5)
todo.show()
todo.save()
