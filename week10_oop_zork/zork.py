import random 

class Riddle:
    def __init__(self, question, answers):
        self.question = question
        self.answers = answers 

    def check(self, reply):
        return reply in self.answers


class Box:
    def __init__(self, material):
        self.material = material
        self.key = False 
 
    def add_key(self):
        self.key = True


class Dragon:
    def __init__(self):
        self.riddles = [
            Riddle("What has to be broken before you can use it?", ["egg"]),
            Riddle("What has keys but can't open locks?", ["piano", "keyboard"]),
            Riddle("What gets wetter the more it dries?", ["towel"]),
            Riddle("What has hands but cannot clap?", ["clock", "watch"]),
            Riddle("What can you catch but not throw?", ["cold", "a cold"]),
        ]
        self.box = None 
        self.silent = False 
        self.current_riddle = None 

    def set_box_with_key(self, box):
        self.box = box 

    def ask(self):
        if self.silent:
            return "Dragon says you were wrong in the past, no more riddles."
        pos = random.randint(0, len(self.riddles)-1)
        self.current_riddle = self.riddles[pos]
        return f"Dragon asks: {self.current_riddle.question}"

    def check(self, reply):
        if self.current_riddle.check(reply):
            return f"Dragon says Correct! The key is in {self.box.material} box"
        else:
            self.silent = True 
            return "Dragon says Wrong."

class Door:
    def __init__(self, direction, destination):
        self.direction = direction
        self.destination = destination


class ExitDoor:
    def __init__(self):
        self.is_locked = True 

    def unlock(self):
        self.is_locked = False


class Room:
    def __init__(self, color):
        self.color = color 
        self.doors = []
        self.exit_door = None 
        self.boxes = []
        self.dragon = None 

    def add_door(self, direction, destination):
        self.doors.append(Door(direction, destination))

    def add_exit(self):
        self.exit_door = ExitDoor()

    def add_box(self, material, with_key):
        box = Box(material)
        if with_key:
            box.add_key()
        self.boxes.append(box)

    def add_dragon(self, dragon):
        self.dragon = dragon

    def get_door_to_direction(self, direction):
        for door in self.doors:
            if door.direction == direction:
                return door 
        return None 

    def __str__(self):
        s = f"You are in the {self.color} room. There is"
        for door in self.doors:
            s += f" a door {door.direction}"
        if len(self.boxes) > 0:
            s += ". There is "
            for box in self.boxes:
                s += f"a {box.material} box" 
        if self.dragon:
            s += ". There is a dragon."
        if self.exit_door:
            s += ". There is the Exit Door "
            if self.exit_door.is_locked:
                s += " locked."
            else:
                s += " unlocked."
        return s
        

class Player:
    def __init__(self, room):
        self.room = room
        self.has_key = False 

    def get_key(self):
        self.has_key = True 

    def move(self, room):
        self.room = room 


class Zork:
    def __init__(self):
        self.rooms = {
            'white': Room('white'),
            'red': Room('red'),
            'yellow': Room('yellow'),
            'green': Room('green'),
            'blue': Room('blue'),
        }
        self.rooms['green'].add_door('west', self.rooms['red'])
        self.rooms['red'].add_door('east', self.rooms['green'])
        self.rooms['red'].add_door('north', self.rooms['yellow'])
        self.rooms['yellow'].add_door('south', self.rooms['red'])
        self.rooms['yellow'].add_door('north', self.rooms['blue'])
        self.rooms['blue'].add_door('south', self.rooms['yellow'])
        self.rooms['blue'].add_door('east', self.rooms['white'])
        self.rooms['white'].add_door('west', self.rooms['blue'])
        self.rooms['white'].add_box("Silver", True)
        self.rooms['red'].add_box("Gold", False)
        dragon = Dragon()  
        dragon.set_box_with_key(self.rooms['white'].boxes[0])
        self.rooms['blue'].add_dragon(dragon)
        self.rooms['green'].add_exit()
        self.player = Player(self.rooms['yellow'])

    def play(self):
        print("ZORK: Welcome to ZORK game. There are 5 rooms: Green, Yellow, Red, Blue, and White.")
        while True:
            print(self.player.room)
            response = input("USER: ")
            if response == "go north":
                door = self.player.room.get_door_to_direction("north")
                if door is not None:
                    self.player.room = door.destination
            elif response == "go south":
                door = self.player.room.get_door_to_direction("south")
                if door is not None:
                    self.player.room = door.destination
            elif response == "go east":
                door = self.player.room.get_door_to_direction("east")
                if door is not None:
                    self.player.room = door.destination
            elif response == "go west":
                door = self.player.room.get_door_to_direction("west")
                if door is not None:
                    self.player.room = door.destination
            elif response == "ask me":
                if self.player.room.dragon:
                    print(self.player.room.dragon.ask())
                    if not self.player.room.dragon.silent: 
                        reply = input("Reply: ")
                        print(self.player.room.dragon.check(reply))
                else:
                    print("No dragon in the room")




    


game = Zork()
game.play()