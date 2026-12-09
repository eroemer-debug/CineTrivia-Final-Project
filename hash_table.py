
class Entry:
    def __init__(self, id, correct_answer):
        self.id = id
        self.correct_answer = correct_answer

class Hash_Table:
    # Constructor
    def __init__(self):
        self.capacity = 11
        self.size = 0
        self.table = [None] * self.capacity

    #Hashes the id for us
    def _hash(self, id):
        return hash(id) % self.capacity
    
    #Resizes the hash table in case the table isn't big enough in its current state
    def _resize(self):
        old_table = self.table
        self.capacity *= 2
        self.table = [None] * self.capacity
        self.size = 0

        for entry in old_table:
            if entry is not None:
                self.insert(entry.id, entry.correct_answer)
    
    #Insert function for hash table
    def insert(self, id, correct_answer):
        if self.size / self.capacity > 0.75:
            self._resize()
    
        index = self._hash(id)

        while self.table[index] is not None:
            if self.table[index].id == id:
                self.table[index].correct_answer = correct_answer
                return
            index = (index + 1) % self.capacity

                
        self.table[index] = Entry(id, correct_answer)
        self.size += 1
    
    #Search function that searches by id and then returns the correct answer based on that id
    def search(self, id):
        index = self._hash(id)

        while self.table[index] is not None:
            if self.table[index].id == id:
                return self.table[index].correct_answer
            index = (index + 1) % self.capacity
        
        return None