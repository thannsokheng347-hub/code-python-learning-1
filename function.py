def hello(word):
    print("Hello",word)
hello("nita")
hello("heng")

def name(*student):
    print("name top 1 ",student[0])
    print("name top 2 ",student[1])
    print("name top 3 ",student[2])
name("nita","lita","lina")