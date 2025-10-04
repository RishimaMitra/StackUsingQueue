from collections import deque

class S1:
    def __init__(self):
        self.q1 = deque()
        self.q2 = deque()

    def push(self,x):
        self.q2.append(x)

        while(self.q1):
          self.q2.append(self.q1.popleft())

        self.q1 , self.q2 = self.q2 , self.q1

    def pop(self):
        if(self.q1):
            self.q1.popleft()

    def top(self):
        if(self.q1):
            return self.q1[0]
        return None
    
    def size(self):
        return len(self.q1)
    

if __name__ == '__main__':
    s = S1()
    s.push(1)
    s.push(2)
    s.push(3)
    print("Size of stack : ",s.size())
    print(s.top())
    s.pop()
    print(s.top())        
    s.pop()
    print(s.top()) 
    print("Size of stack : ",s.size())


