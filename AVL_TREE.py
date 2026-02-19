class Node:
  def __init__(self, x, y):
    self.P = None
    self.L = None
    self.R = None
    self.x = x
    self.y = y
    self.h = -1
    self.balance=0
    self.maxY=y
     
  def __str__(self):
    return str(self.x)+","+str(self.y)

def submitters():
  #this function prints both submitters ids.
  #please change "id1" and "id2" to the ids of the submmiters.
  #if you are submitting alone, the 2nd id would be left as 999999999
  id1 = "213760689"
  id2 = "209801364"
  print(id1+", "+id2)

#Do not change any of the lines above this one except for your correct id.

#Do not change any of the following methods names or definitions.
class Ex4:
    def __init__(self):
        self.root=None

    def Assign_height(self, node):
        if not node.R and not node.L:
            node.h=0

        elif not node.R:
            node.h=node.L.h+1
            node.balance=node.h

        elif not node.L:
            node.h=node.R.h+1
            node.balance=node.h

        else:
            node.h=1+max(node.L.h, node.R.h)
            node.balance=node.L.h-node.R.h

    def Assign_max_y(self, node):
        if node.R and node.L:
            node.maxY=max(node.R.maxY, node.L.maxY, node.y)

        elif not node.R:
            node.maxY=max(node.L.maxY, node.y)

        else:
            node.maxY=max(node.R.maxY, node.y)


    def Max_y_in_range(self, x1, x2):
        if x2 < x1:
            return self.Max_y_in_range(x2, x1)
        
        LCA=self.FindLCA(x1, x2)
        if not LCA:
            return None
         
        y1, y2=float('-inf'), float('-inf')
        temp=LCA.L
        while temp:
            if temp.x >= x1:
                if temp.R:
                    y1=max(temp.y, temp.R.maxY, y1)
                else:
                    y1=max(y1, temp.y)
                if temp.x == x1:
                    break 
                temp=temp.L
            else:
                temp=temp.R
        temp=LCA.R
        while temp:
            if temp.x <= x2:
                if temp.L:
                    y2=max(temp.L.maxY, temp.y, y2)
                else:
                    y2=max(y2, temp.y)
                if temp.x == x2:
                    break
                temp=temp.R
            else:
                temp=temp.L

        return max(LCA.y, y1, y2)


    def FindLCA(self, x1, x2):
        if x1>x2:
            return self.FindLCA(x2, x1)
        node=self.GetRoot()
        while node:
            if node.x < x1 and node.x < x2:
                node = node.R
            elif node.x > x1 and node.x > x2:
                node = node.L
            elif node.x == x1 or node.x == x2:
                return node
            else:
                return node

  
    def BSTInsert(self, node, x,y):
        while True:            
            if x> node.x:
                if node.R is not None:
                    node=node.R

                else:
                    new_node=Node(x,y)
                    new_node.P=node
                    node.R=new_node
                    return new_node
                
            elif x<node.x:
                if node.L is not None:
                    node=node.L

                else:
                    new_node=Node(x,y)
                    new_node.P=node
                    node.L=new_node
                    return new_node
          

    def Insert(self, x, y):
        flag=True
        if self.root is None:
            node = Node(x,y)
            node.h = 0
            self.root = node
            
    
        else:
            node=self.BSTInsert(self.GetRoot(), x, y)
            if not node:
                return #node exists in the tree
            
            while node:
                self.Assign_height(node)
                if flag:
                    if abs(node.balance)==2:
                        self.Balance(node)
                        flag=False
                        continue
                
                if node.P:
                    if node.P.maxY < node.maxY:
                        node.P.maxY = node.maxY
                node=node.P
          

    def Balance(self, node):
        # right balance
        if node.L and node.L.L:
            if not node.R or node.L.h > node.R.h:
                if not node.L.R or node.L.L.h > node.L.R.h:
                    temp=node.L #node Y
                    temp.P=node.P
                    node.P=temp
                    node.L=temp.R
                    temp.R=node
                    if temp.P:
                        if temp.x<temp.P.x:
                            temp.P.L=temp
                        else:
                            temp.P.R=temp
                    else:
                        self.root=temp

                    if node.R or node.L:
                        self.Assign_height(node)
                        self.Assign_max_y(node)

                    else:
                        node.maxY=node.y

                    temp.maxY=max(temp.R.maxY, temp.L.maxY, temp.y)
            
        # left balance
        elif node.R and node.R.R:
            if not node.L or node.L.h < node.R.h:
                if not node.R.L or node.R.L.h < node.R.R.h:
                    temp=node.R
                    temp.P=node.P
                    node.P=temp
                    node.R=temp.L
                    temp.L=node

                    if temp.P:
                        if temp.x<temp.P.x:
                            temp.P.L=temp
                        else:
                            temp.P.R=temp
                    else:
                        self.root=temp

                    if node.R or node.L:
                        self.Assign_height(node)
                        self.Assign_max_y(node)
                    
                    else:
                        node.maxY=node.y

                    temp.maxY=max(temp.R.maxY, temp.L.maxY, temp.y)
            
        # left right balance
        elif node.L and node.L.R:
            if not node.R or node.L.h > node.R.h:
                if not node.L.L or node.L.L.h < node.L.R.h:
                    temp=node.L.R #node Z
                    node.L.R=temp.L
                    temp.L=node.L
                    node.L.P=temp
                    temp.P=node
                    node.L=temp
                    temp=temp.L

                    if temp.R or temp.L:
                        self.Assign_height(temp)
                        self.Assign_max_y(temp)
                        
                    else:
                        temp.maxY=temp.y
                        temp.h=0
                    temp=temp.P

                    if temp.y < temp.L.maxY:
                        temp.maxY=temp.L.maxY

                    return self.Balance(node)
        
        # right left balance
        elif node.R and node.R.L:
            if not node.L or node.L.h < node.R.h:
                if not node.R.R or node.R.L.h > node.R.R.h: 
                    temp=node.R.L #node Z
                    node.R.L=temp.R
                    temp.R=node.R
                    node.R.P=temp
                    temp.P=node
                    node.R=temp
                    temp=temp.R

                    if temp.R or temp.L:
                        self.Assign_height(temp)
                        self.Assign_max_y(temp)
                        
                    else:
                        temp.maxY=temp.y
                        temp.h=0
                    temp=temp.P

                if temp.y < temp.R.maxY:
                    temp.maxY=temp.R.maxY

                return self.Balance(node)
            
            
    def Succ(self, node):
        if node.R:
            node=node.R
            while node.L:
                node=node.L

            return node
        
        else:
            while node:
                if node.P and node.P.L is node:
                    return node.P
                
                else:
                    node=node.P
        

    def findK(self, x, y):
        node=self.GetRoot()
        while node:
            if node.x==x:
                return node
            
            elif node.x < x:
                node=node.R

            elif node.x > x:
                node=node.L
        return None


    def BSTDelete(self, x, y):
        node=self.findK(x,y)
        deleted_node=node

        #node has not been found
        if not node:
            return node, deleted_node
        
        temp=self.Succ(node)

        #if node was the root of the AVL, updating the root of the AVL to be temp, the successor of node
        if not node.P:
            self.root=temp

        p_node=node.P
        right_node=node.R

        while True:
            #disconnecting the parent of node from node
            if not node.L and not node.R: 
                if node.P.x < x:
                    node.P.R=None
                    return node.P, deleted_node
                
                else:
                    node.P.L=None
                    return node.P, deleted_node
                
            #node does not have a left child
            elif not node.L:
                #the successor of node, temp, was node's parent
                if temp and node.P is node:
                    return temp, deleted_node
                
                #updating the parent child
                if node.P.x < x: 
                    node.P.R=node.R
                    return node.P, deleted_node
                
                else:
                    node.P.L=node.R
                    return node.P, deleted_node
                
            #node does not have a right child
            elif not node.R:
                #updating the parent child
                if node.P.x < x: 
                    node.P.R=node.L
                    return node.P, deleted_node
                
                else:
                    node.P.L=node.L
                    return node.P, deleted_node
                
            #node has two childrent, connecting the children of node to the correct parent
            else:
                temp.L=node.L
                temp.L.P=temp
                node.L=None
                node.R=temp.R

                if node.R:
                    node.R.P=node

                if temp.P:
                    if temp.P.x < temp.x:
                        temp.P.R=node
                    else:
                        temp.P.L=node
                
                #if right node is not temp, so right node is bigger than temp because otherwise right node would have been the successor of node
                if right_node is not temp:
                    temp.R=right_node
                    right_node.P=temp

                node.P=temp.P
                temp.P=p_node
                if temp.P:
                    if temp.P.x > temp.x:
                        temp.P.L=temp
                    else:
                        temp.P.R=temp

          
    def Delete(self, x, y):
        node, deleted_node=self.BSTDelete(x,y)
    
        #node has not been found so returning None
        if not deleted_node:
            return deleted_node
        
        deleted_node.L=None
        deleted_node.R=None
        deleted_node.P=None
        #the node is the root, updating the root of the AVL
        if not node.P:
            self.root=node

        #climbing up to the root, included, of the AVL and fixing the tree so that the tree will remain AVL
        while node:
            self.Assign_height(node)

            if abs(node.balance)==2:
                self.Balance(node)
                
            if node.P:
                if node.P.maxY < node.y:
                    node.P.maxY = node.y

            if(node.maxY==y):
                if node.R or node.L:
                    self.Assign_max_y(node)
                else:
                    node.maxY=node.y

            node=node.P

        return deleted_node


    def GetRoot(self):
        return self.root
    
    def inorder(self, node):
        if node is None:
            return
        
        self.inorder(node.L)
        print(f"(x={node.x}, y={node.y})")
        self.inorder(node.R)


def Concat(T1, x, y, T2):
    T3=Ex4()
    t1=T1.GetRoot()
    t2=T2.GetRoot()
    t1maxX=0
    t2minX=0

    #making sure that T1 and T2 meet the needed terms in order to concat both of them
    while t1.R:
        t1 = t1.R

    t1maxX=t1.x

    while t2.L:
        t2 = t2.L

    t2minX=t2.x

    if not (t1maxX < x and t2minX > x):
        return None

    t1=T1.GetRoot()
    t2=T2.GetRoot()
    new_node=Node(x,y)
    
    #both T1 and T2 are the same height so the new node will be the root of T3
    if abs(t1.h-t2.h)<=1:
        new_node.L=t1
        new_node.R=t2
        new_node.h=t1.h + 1
        T3.root=new_node
        return T3
    
    #T2 height is larger so we will "add" T1 and the new node to T2
    elif t1.h < t2.h:
        while t2.h - 1 > t1.h:
            t2 = t2.L

        new_node.L = t1
        new_node.R = t2
        new_node.P = t2.P
        t2.P = new_node
        t1.P = new_node
        if new_node.P:
            new_node.P.L = new_node
        T3.root=T2.GetRoot()
    
    #T1 height is larger so we will "add" T2 and the new node to T1
    else:
        while t1.h - 1 > t2.h:
            t1 = t1.R

        new_node.L = t1
        new_node.R = t2
        new_node.P = t1.P
        t2.P = new_node
        t1.P = new_node
        if new_node.P:
            new_node.P.R = new_node
        T3.root=T1.GetRoot()
        
    #making sure T3 is an AVL tree, if not fixing T3
    while new_node:
        new_node.h=1+max(new_node.L.h, new_node.R.h)
        new_node.balance=new_node.L.h-new_node.R.h
        if new_node.R and new_node.L:
            new_node.maxY=max(new_node.R.maxY, new_node.L.maxY, new_node.y)

        elif not new_node.R:
            new_node.maxY=max(new_node.L.maxY, new_node.y)

        else:
            new_node.maxY=max(new_node.R.maxY, new_node.y)


        if abs(new_node.balance)==2:
            T3.Balance(new_node)

        new_node=new_node.P

    return T3

if __name__ == '__main__':
	#Basic tests
    t1 = Ex4()
    t2 = Ex4()

    t1.Insert(11,4)
    t1.Insert(10,5)
    t1.Insert(12,9)

    t2.Insert(6,2)
    t2.Insert(5,3)
    t2.Insert(1,4)
    t2.Insert(3,1)
    print(t2.Max_y_in_range(2,6)) # prints 3
    t2.Insert(2,7)
    t2.Insert(7,3)
    print(t2.Max_y_in_range(2,6)) # prints 7

    t3 = Concat(t2,8,6,t1)
    print(t3.Max_y_in_range(4,11)) # prints 6
    print(t3.Delete(8,6)) # prints 8,6
    print(t3.Max_y_in_range(4,11)) # prints 5
    print(t3.Delete(8,6)) # prints None
