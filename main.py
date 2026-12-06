# ST1507 Data Structures and Algorithms (AI) | AY2026/27 Semester 2
# CA1: MRT Service Route Editor
# Implement the TODOs. Do not change the required public API.
# Scope: linked-list route edits and undo; no graph pathfinding or GUI required.
from pathlib import Path
import csv

class StationStop:
    """One stop; repeated codes must still have different node identities."""
    def __init__(self, code, name, line): #automatically run when create new object
        self.code = code
        self.name = name
        self.line = line
        self.prev = None
        self.next = None   #created new station object, not connected to any other station yet
                           # so put none
    def __str__(self):
        # TODO: return '[CODE: Name]'
        return f"[{self.code}: {self.name}]" #only when use when have print()


class UndoStack:
    """Implement your own LIFO abstraction. A list backing store is allowed.
    Store compact edit records, never whole-route snapshots.
    You may add your own record class(es) or use tuples/dictionaries.
    """
    def __init__(self): #runs automatically when you create an UndoStack object.
        # TODO: initialize an empty history
        self.__history = []

    def push(self, record):
        self.__history.append(record) #add records to the end of the list
        # raise NotImplementedError('UndoStack.push')

    def pop(self):
        # TODO: return the newest record; return None when empty
        if self.is_empty(): 
            return None
        else:
            return self.__history.pop()
        #raise NotImplementedError('UndoStack.pop')

    def is_empty(self):
        return self.__history == [] #return true or false
       


class ServiceRoute:
    """Implement a doubly linked list and identity-preserving undo.
    Expose head and tail (None when empty). No list may store live node order.
    For all anchor arguments, None means the virtual position before head.
    Validate every edit fully before changing any link or history record.
    """
    def __init__(self, station_table, initial_codes=None): #None is the default value.
        # TODO: initial_codes is a list of codes; None means an empty list.
        # Create a distinct StationStop for each occurrence; empty history.
        # Unknown initial code -> ValueError.
        self.head = None
        self.tail = None
        self.__history = UndoStack()
        self.station_table = station_table
      
        if initial_codes is None:
            initial_codes = []
        
        for code in initial_codes:
            if type(code) != str or code not in self.station_table: #if not string or not in station_table
                raise ValueError("Invalid station code")
            
            else:
                name, line = self.station_table[code]     #retrive name and line(tuple unpacking)
                new_node = StationStop(code, name, line) #create new node
                if self.head is None:
                    self.head = new_node
                    self.tail = new_node
                else:
                    self.tail.next = new_node
                    new_node.prev = self.tail
                    self.tail = new_node     #update the tail
                

       

    def search_first(self, code):  #self refers to the current ServiceRoute object(route)
        # TODO: first live matching node, otherwise None. No history change.
        current = self.head
        while current != None: #Keep looping as long as current is pointing to a node
            if current.code == code:
                return current  #returns the whole node so code, name, line
            current = current.next
        return None   #reached the end without finding the station

        

    def insert_after(self, anchor, code):
        # TODO: new node after live anchor, or at head for None.
        # Return True on change, False on invalid input.
        # Check whether station code exists
        if type(code) != str or code not in self.station_table: # if station code does not exist or not string
            return False
        
        name, line = self.station_table[code]   #create new node
        new_node = StationStop(code, name, line)

         # Insert at head if anchor is None
        if anchor is None:
            if self.head is None:
                self.head = new_node
                self.tail = new_node
            else:
                new_node.next = self.head #make the new_node head
                self.head.prev = new_node
                self.head = new_node
        # Insert after an existing anchor
        else:
            current = self.head     #check of anchor belongs in the current route
            anchor_found = False

            while current != None:
                if current is anchor:
                    anchor_found = True
                    break
                current = current.next

            if not anchor_found:
                return False

            old_next = anchor.next

            new_node.prev = anchor
            new_node.next = old_next

            if old_next is None:   #if nothing beside anchor
                self.tail = new_node
            else:
                old_next.prev = new_node

            anchor.next = new_node

        self.__history.push(("insert", new_node))
        return True


    def delete_after(self, anchor):
        # TODO: remove successor (or head for None); detach its prev/next.
        # Return True on change, False if invalid or no target.

        #Delete the head when anchor is None
        if anchor is None:  
            target = self.head

            if target is None:
                return False   #route is empty, so there is nothing to delete.

            if self.head.next is None:   #only have 1 node in route = delete head
                self.head = None         
                self.tail = None
            else:
                self.head = self.head.next #delete head, next node become head
                self.head.prev = None
        #Delete the node after an existing anchor
        else:

        # Check whether anchor belongs to the route
            current = self.head
            anchor_found = False 

            while current is not None:
                if current is anchor:
                    anchor_found = True
                    break
                current = current.next

            if not anchor_found:
                return False

            target = anchor.next #thing to delete

            if target is None:
                return False    #nothing beside anchor, so nothing that can be deleted

            if target.next is None:
                self.tail = anchor 
            else:
                target.next.prev = anchor #this connects the node next to target to connect to anchor

            anchor.next = target.next #connect target.next to anchor

        #save the deleted node's original neighbours
        old_prev = target.prev
        old_next = target.next

        # Detach the deleted node(disconnects the deleted node from the linked list)
        target.prev = None
        target.next = None

        # Record deletion for undo
        self.__history.push(("delete", target, old_prev, old_next))
        return True

    def replace_after(self, anchor, code):
        # TODO: update successor metadata in place, preserving node identity.
        # Same code, invalid code, invalid anchor, no target -> False.
        
        if type(code) != str or code not in self.station_table:
            return False
        # Find the target node
        if anchor is None:
            target = self.head #replace head node

            if target is None:
                return False    #route is empty
        else:
            current = self.head
            anchor_found = False

            # Check whether anchor exists in the route
            while current is not None:
                if current is anchor:
                    anchor_found = True
                    break
                current = current.next

            if not anchor_found: # if anchor_found = False(cannot find) 
                return False
            
            # Target is the node after anchor
            target = anchor.next

            if target is None: #nothing beside anchor, so nothing to replace
                return False

        # Check whether the target already has the same code
        if target.code == code:
            return False
        # Save the original metadata for undo
        old_code = target.code
        old_name = target.name
        old_line = target.line

         # Get the new station information
        name, line = self.station_table[code]

        # Update the target node's metadata
        target.code = code
        target.name = name
        target.line = line

        # Save the operation in undo history
        self.__history.push(("replace", target, old_code, old_name, old_line))

        return True


    def move_block_after(self, source_prev, length, destination):
        # TODO: move exactly length consecutive nodes after source_prev
        # to immediately after destination. Both None anchors mean head.
        # Interpret anchors in the ORIGINAL route, before cutting.
        # Preserve block order and all node identities. See brief for no-ops.

        # Check whether length is valid
        if type(length) is not int or length < 1:
            return False

        #Check whether source_prev belongs to the route
        if source_prev is not None:
            current = self.head
            source_found = False
        
            while current is not None:
                if current is source_prev:
                    source_found = True
                    break
                current = current.next
        
            if not source_found:
                return False

        #Find the first node of the block
        if source_prev is None:
            first = self.head    # block starts at head
        else:
            first = source_prev.next #block starts after source_prev

        if first is None:  #route is empty or if source_prev is the tail = no nodes
            return False
        
            
        # Check whether destination belongs to the route
        if destination is not None:
            current = self.head
            destination_found = False

            while current is not None:
                if current is destination:
                    destination_found = True
                    break
                current = current.next

            if not destination_found:
                return False

        # Find the last node of the block
        last = first

        for i in range(length - 1): #first already counts as node 1 so -1
            if last.next is None:
                return False
            last = last.next

        # Check whether destination is inside the block
        current = first

        while current is not None:
            if current is destination:
                return False

            if current is last: # if first = last means destination not inside
                break

            current = current.next

        if source_prev is None and destination is None:
            return False

        if destination is source_prev: #if destination same as source_prev
            return False

        after_block = last.next #node immediately after block

        if destination is None: # none = insert at the beginning of the route
            destination_next = self.head #keep so that can connect this to the last node ofmoving block
        else:
            destination_next = destination.next #keep node immediately after destination so can reconnect later on

        # Remove the block from its original position
        if source_prev is None: #block starts at the very beginning
            self.head = after_block #move to head after block move
        else:
            source_prev.next = after_block #connect to source_prev after block moves away

        if after_block is not None:
            after_block.prev = source_prev #connect the node after block to source_prev
        else:
            self.tail = source_prev #move to tail after block move

        # Attach the block after destination
        if destination is None: #block becomes new begining(entire block will be moved to the front of the route)
            self.head = first
        else:
            destination.next = first

        first.prev = destination
        last.next = destination_next

        if destination_next is not None:
            destination_next.prev = last
        else:
            self.tail = last

        self.__history.push(
            ("move", first, last, source_prev, after_block, destination, destination_next)
        )

        return True
        

    def undo(self):
        # TODO: undo one successful edit; True if undone, False if empty.
        # Reattach the SAME deleted objects. No redo and no new history.
        #raise NotImplementedError('ServiceRoute.undo')
        if self.__history.is_empty(): #undo stack empty, no operation to reverse
            return False

        record = self.__history.pop() #removes and returns most recently saved history record(LIFO)
        operation = record[0] #Reads the first item to find out which operation(inside the tuple)

        if operation == "insert":
            node = record[1]     # retirve node from the 2nd item

            if node.prev is None:
                self.head = node.next
            else:
                node.prev.next = node.next #replace the node

            if node.next is None:
                self.tail = node.prev
            else:
                node.next.prev = node.prev #replace the node

            node.prev = None #detach previous nodes
            node.next = None

        

        elif operation == "delete":
            node = record[1]
            old_prev = record[2]
            old_next = record[3]

            if old_prev is None:
                self.head = node
            else:
                old_prev.next = node

            if old_next is None:
                self.tail = node
            else:
                old_next.prev = node

            node.prev = old_prev
            node.next = old_next

        elif operation == "replace":
            node = record[1]
            old_code = record[2]
            old_name = record[3]
            old_line = record[4]

            node.code = old_code
            node.name = old_name
            node.line = old_line

        elif operation == "move":
            first = record[1]
            last = record[2]
            source_prev = record[3]
            after_block = record[4]
            destination = record[5]
            destination_next = record[6]

            # Remove block from its current position
            if destination is None:
                self.head = destination_next #means destination next is head
            else:
                destination.next = destination_next #restore original destination_next

            if destination_next is not None:
                destination_next.prev = destination #restore destination
            else:
                self.tail = destination  #destination is last node

            # Restore block to original position
            if source_prev is None: #means block started at head
                self.head = first
            else:
                source_prev.next = first

            if after_block is None: #last is tail
                self.tail = last
            else:
                after_block.prev = last

            first.prev = source_prev #restore blocks own connection
            last.next = after_block
        return True

    def __len__(self):
        # TODO: number of live stops
        count = 0
        current = self.head

        while current is not None:
            count += 1
            current = current.next

        return count


    def __str__(self): #o decide what gets displayed when you print your ServiceRoute object
        # TODO: forward traversal; '[EW1: Pasir Ris] <-> [EW2: Tampines]'
        # Empty -> '(empty)'
        if self.head is None:
            return "(empty)"
        current = self.head 
        output = ''
        firstNode = True

        while current is not None:
            if firstNode == True:
                output += str(current)
                firstNode = False
            else:
                output += " <-> " + str(current)

            current = current.next
        return output
  

    def to_reverse_string(self):
        # TODO: follow prev pointers from tail using the same text format.
        # Empty -> '(empty)'

        if self.tail is None:
            return "(empty)"

        current = self.tail
        output = ""
        lastNode = True

        while current is not None:
            if lastNode == True:
                output += str(current)
                lastNode = False
            else:
                output += " <-> " + str(current)
            current = current.prev
        return output
       



def is_valid_station_code(code):
    valid_prefixes = ["EW", "NS", "NE", "CC", "DT", "TE", "CG"] #list of valid mrt station prefixes

    for prefix in valid_prefixes: # Go through each prefix in the list
        if code.startswith(prefix): #Checks whether the station code starts with that prefix
            # Get the numbers after the prefix
            number = code[len(prefix):]  #len(prefix) gets the number of characters in the prefix, it will give us the index where number starts
                                         #and then we can get our number

            # Check that the number is not empty or starting with 0
            if number == "" or number[0] == "0":
                return False

            for digit in number:
                if digit not in "0123456789":
                    return False

            return True

    return False


def load_station_table_from_csv(path):
    """TODO: UTF-8 CSV with header code,name,line -> {code: (name, line)}.
    Strip fields; skip blank rows. Invalid rows/header/duplicates -> ValueError.
    File/permission errors propagate. See brief for complete validation.
    """

    station_table = {}
    header_found = False

    valid_lines = [
        "East-West",
        "North-South",
        "North East",
        "Circle",
        "Downtown",
        "Thomson-East Coast",
        "Changi Airport"
    ]

    with open(path, "r", encoding="utf-8", newline="") as file: #open and read csv file
        reader = csv.reader(file)

        for row in reader:
            cleaned_row = []

            for field in row: #Goes through each item in the current row
                cleaned_row.append(field.strip()) #remove spaces before and after the text and add it into cleaned_row

            blank_row = True

            for field in cleaned_row: #check every field
                if field != "":  #check if field is empty
                    blank_row = False #its not empty

            if blank_row == False: #only process the row if it is not completely empty

                if header_found == False:
                    if cleaned_row != ["code", "name", "line"]: #if not exactly
                        raise ValueError("Invalid CSV header")

                    header_found = True #the next non-empty rows will be treated as station data instead of headers

                else:
                    if len(cleaned_row) != 3: #check that there are 3 fields
                        raise ValueError("Invalid CSV row")

                    code = cleaned_row[0]
                    name = cleaned_row[1]
                    line = cleaned_row[2]

                    if is_valid_station_code(code) == False: #calls the function ontop
                        raise ValueError("Invalid station code")

                    if name == "":
                        raise ValueError("Station name cannot be empty")

                    if line not in valid_lines:
                        raise ValueError("Invalid MRT line")

                    if code in station_table:
                        raise ValueError("Duplicate station code")

                    station_table[code] = (name, line) # station info added into dictionary
                    #key is the station code, while the value is a tuple containing the station name and line

    if header_found == False:
        raise ValueError("Missing CSV header")

    if len(station_table) == 0: #If the dictionary contains zero stations
        raise ValueError("Station catalog is empty")

    return station_table





def load_route_from_txt(path, station_table):
    """TODO: UTF-8, one code per line; ignore blanks and whole-line # comments.
    Unknown/invalid code -> ValueError. Empty route is valid.
    Return a ServiceRoute with no undo history. File errors propagate.
    """

    # Create an empty list to store the station codes
    initial_codes = []

    # Open the TXT file using UTF-8 encoding
    with open(path, "r", encoding="utf-8") as file:

        # Read the file one line at a time
        for line in file:

            # Remove spaces before and after the line
            code = line.strip()

            # Skip blank lines and lines that start with #
            if code != "" and code[0] != "#":

                # Check whether the station code has a valid format
                if is_valid_station_code(code) == False: #Call the function
                    raise ValueError("Invalid station code")

                # Check whether the station code exists in the station table
                if code not in station_table:
                    raise ValueError("Unknown station code")

                # Add the valid station code to the list
                initial_codes.append(code)

    # Create and return the ServiceRoute using the valid station codes
    return ServiceRoute(station_table, initial_codes)



def run_demo():
    # Supplied demonstration, not an implementation or an exhaustive test.
    folder = Path(__file__).resolve().parent
    table = load_station_table_from_csv(folder / 'station_data.csv')
    route = load_route_from_txt(folder / 'route_1.txt', table)
    print('Initial:', route)
    first_simei = route.search_first('EW3')
    pasir_ris = route.search_first('EW1')
    bedok = route.search_first('EW5')
    saved_tanah_merah = first_simei.next
    print('Search:', first_simei)
    print('Insert:', route.insert_after(first_simei, 'EW8'))
    print(route)
    print('Delete:', route.delete_after(first_simei))
    print(route)
    print('Replace:', route.replace_after(first_simei, 'EW22'))
    print(route)
    print('Move:', route.move_block_after(pasir_ris, 2, bedok))
    print(route)
    print('Reverse:', route.to_reverse_string())
    print('Undo move:', route.undo())
    print(route)
    print('Undo replace:', route.undo())
    print(route)
    print('Same Tanah Merah object:',
          first_simei.next is saved_tanah_merah)
    print('Undo delete:', route.undo())
    print(route)
    print('Undo insert:', route.undo())
    print(route)
    print('Empty history:', route.undo())

def run_personal_demo():
    # Personal demonstration
    folder = Path(__file__).resolve().parent
    table = load_station_table_from_csv(folder / 'station_data.csv')
    route = load_route_from_txt(folder / 'personal_route.txt', table)

    print('Initial:', route)

    #search for stations
    first_clementi = route.search_first('EW23')
    bukit_panjang = route.search_first('DT1')
    saved_jurong_east = first_clementi.next

    #Test duplicate station node
    second_clementi = first_clementi.next
    while second_clementi is not None:
        if second_clementi.code == first_clementi.code:
            break
        second_clementi = second_clementi.next

    if second_clementi is not None:
        print('Same station code:',
              first_clementi.code == second_clementi.code)
        print('Different node objects:',
              first_clementi is not second_clementi)
    else:
        print('No repeated Clementi found')

    #Test Insert operation
    print('Search:', first_clementi)
    print('Insert:', route.insert_after(first_clementi, 'EW8'))
    print(route)

    #Test delete operation
    print('Delete:', route.delete_after(first_clementi))
    print(route)

    #Test replace operation
    print('Replace:', route.replace_after(first_clementi, 'EW22'))
    print(route)

    # Test Move block operation
    print('Move:', route.move_block_after(first_clementi, 2, bukit_panjang))
    print(route)

    # Test reverse display
    print('Reverse:', route.to_reverse_string())
    print(route)

    # Test undo operations
    print('Undo move:', route.undo())
    print(route)
    print('Undo replace:', route.undo())
    print(route)
    print('Same Jurong East object:',
          first_clementi.next is saved_jurong_east)
    print('Undo delete:', route.undo())
    print(route)
    print('Undo insert:', route.undo())
    print(route)
    print('Empty history:', route.undo())

    # Test invalid station code
    before = str(route)
    result = route.insert_after(first_clementi, 'EW999')
    print('Invalid insert:', result)
    print('Route unchanged:', str(route) == before)
    print(route)

    # Test invalid data types
    print('Invalid insert type:',
          route.insert_after(first_clementi, ['EW22']))
    
    print('Invalid replace type:',
          route.replace_after(first_clementi, ['EW22']))
    
    # Test __init__() with a list
    try:
        test_route = ServiceRoute(table, [['EW22']])
    except ValueError:
        print('ValueError correctly raised')

if __name__ == '__main__':
    try:
        run_demo()
        run_personal_demo()

    except NotImplementedError as error:
        print('Starter loaded successfully. TODO:', error)
        print('Complete the required methods, then run python main.py again.')

