class Node:
    def __init__(self,data):
      self.data = data
      self.next = None

def insertNodeAtTheBeginnig(data):
    global head
    newNode = Node(data)
    
    if (head == None):
        head = newNode
    else:
        newNode.next = head
        head = newNode
        
def insertNodeAtTheEnd(data):
    global head
    newNode = Node(data)
    
    if(head == None):
        head = newNode
    else:
        current = head
        while(current.next != None):
            current = current.next
        current.next = newNode
        
def insertNodeAtTheGivenNode(data, node):
    global head
    newNode = Node(data)
    
    if(head == None):
        head = newNode
    else:
        current = head
        prev = head
        
        while(prev.data != node):
            prev = current 
            current = current.next
            
            if(current == None):
                print ("The node does not exist")
                return
    newNode.next = current
    prev.next = newNode
    
def traverseLinkedList():
    current = head
    while(current):
        print(current.data, end=" -> ")
        current = current.next

node1 = Node("Biyernes ay puno ng pagmamahalan Mga puso natin ay sadyang nag-aawitan")
head = node1

insertNodeAtTheBeginnig("Huwebes ay inibig din kita")
insertNodeAtTheBeginnig("Martes nang tayo'y muling nagkita")
insertNodeAtTheBeginnig("Lunes nang tayo'y magkakilala")

insertNodeAtTheEnd("Sabado, tayo'y biglang nagkatampuhan")
insertNodeAtTheEnd("At pagsapit ng Linggo, giliw, ako'y iyong iniwan")

insertNodeAtTheGivenNode("Miyerkules, nagtapat ka ng 'yong pag-ibig","Martes nang tayo'y muling nagkita")

traverseLinkedList()



