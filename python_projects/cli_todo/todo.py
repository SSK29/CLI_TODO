
tasks=[]
while True:
 print("1.Add 2.View 3.Exit")
 c=input("> ")
 if c=="1":
  tasks.append(input("Task: "))
 elif c=="2":
  for i,t in enumerate(tasks): print(i+1,t)
 else:
  break
