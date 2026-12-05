import os
import tkinter as tk

class HPFiles:
    def __init__(self, dir=None):
        self.dir = dir
    
    def create_ch(self, name):
        try:
            with open(f"memory/user/{name if ".txt" in name else name + ".txt"}", "x") as f:
                return True
        except FileExistsError:
            return False
        except OSError:
            return "invalid"
        
        
        