# counter.py

class Counter:
    
    def __init__(self):
        self._strokes = ""
        self._limit = 100

    def getValue(self):
        return self._strokes
    
    def click(self):
        self._strokes += "|"
        if len(self._strokes) > self._limit:
            print("Limit Exceeded")
    

        
    def reset(self):
        self.value = 0
        

    def setLimit(self, max):
        self._limit = max


    
    