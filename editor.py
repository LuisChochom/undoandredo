from deque import Deque

class ActionManager:
    def __init__(self):
        self.history = Deque()  # Para Undo
        self.redo_stack = Deque() # Para Redo
        self.current_state = ""

    def execute_action(self, new_text):
        if not new_text.strip():
            return False, "La acción no puede estar vacía."
        
        # Al realizar una acción nueva, el historial de redo se limpia
        self.history.add_front(self.current_state)
        self.current_state = new_text
        self.redo_stack = Deque() 
        return True, "Acción registrada."

    def undo(self):
        if self.history.is_empty():
            return False, "Nada que deshacer."
        
        self.redo_stack.add_front(self.current_state)
        self.current_state = self.history.remove_front()
        return True, "Deshacer completado."

    def redo(self):
        if self.redo_stack.is_empty():
            return False, "Nada que rehacer."
        
        self.history.add_front(self.current_state)
        self.current_state = self.redo_stack.remove_front()
        return True, "Rehacer completado."

    def get_history_list(self):
        return self.history.get_items()