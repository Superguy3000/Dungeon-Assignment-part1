import general_mykyta as gen
import random
class Space:
    def __init__(self,objects,is_wall = False):
        self.is_wall = is_wall
        self.objects = []
    def get_symbol(self):
        return "◻" if self.is_wall else "-"

class Dungeon:
    def __init__(self,width,height):
        self.width = width
        self.height = height
        self.grid = []
        for i in range(width):
            list1 = []
            for j in range(height):
                list1.append(Space([]))
            self.grid.append(list1)
        
    def is_valid_position(self,x,y):
        return 0<= x < self.width and 0<=y < self.height
    def get_space(self,x,y):
        if self.is_valid_position(x,y):
            return self.grid[x][y]
        else:
            return None
    def set_wall(self,x,y):
        if self.is_valid_position(x,y) and not self.grid[x][y].is_wall:
            self.grid[x][y].is_wall = True
            return True
        else:
            return False
    def display(self):
        for i in range(self.height):
            for j in range(self.width):
                
                print(self.grid[j][self.height-i-1].get_symbol(),end=" ")
            print()

def main():
    dungeon = Dungeon(10,10)
    for i in range(dungeon.height):
        dungeon.set_wall(0,i)
        dungeon.set_wall(dungeon.width-1,i)
    for i in range(dungeon.width):
        dungeon.set_wall(i,0)
        dungeon.set_wall(i,dungeon.height-1)
        num = 0
    while num < 6:
        if dungeon.set_wall(random.randint(1,dungeon.width-2),random.randint(1,dungeon.height-2)):
            num += 1
    print(dungeon.get_space(0,0))
    print(dungeon.get_space(0,0).get_symbol())
    print(dungeon.get_space(-1,0))
    print(dungeon.get_space(10,0))
    print(dungeon.set_wall(0,10))
    dungeon.display()
    dungeon2 = Dungeon(4,3)
    dungeon2.set_wall(random.randint(0,dungeon2.width-1),random.randint(0,dungeon2.height-1))
    print()
    dungeon2.display()
    print()
    dungeon.display()
if __name__ == "__main__":
    main()
            
