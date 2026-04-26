import tkinter as tk
import ctypes
import random
import threading
import time

class CursorSparkle:
    def __init__(self):
        self.root = None
        self.canvas = None
        self.particles = []
        self.colors = ['#FF0000', '#00FF00', '#0000FF', '#FFFF00', '#FF00FF', '#00FFFF', '#FFA500']
        self.running = True
        
        # Start the tkinter loop in a separate thread
        self.thread = threading.Thread(target=self._run_overlay, daemon=True)
        self.thread.start()

    def _run_overlay(self):
        self.root = tk.Tk()
        self.root.title("Cursor Sparkle Overlay")
        
        # Make window full screen and transparent
        screen_w = self.root.winfo_screenwidth()
        screen_h = self.root.winfo_screenheight()
        self.root.geometry(f"{screen_w}x{screen_h}+0+0")
        
        self.root.overrideredirect(True)
        self.root.attributes("-topmost", True)
        self.root.attributes("-transparentcolor", "white")
        self.root.attributes("-alpha", 1.0)
        self.root.config(bg='white')

        # Make it click-through on Windows
        try:
            hwnd = self.root.winfo_id()
            # GWL_EXSTYLE = -20
            # WS_EX_LAYERED = 0x80000
            # WS_EX_TRANSPARENT = 0x20
            style = ctypes.windll.user32.GetWindowLongW(hwnd, -20)
            ctypes.windll.user32.SetWindowLongW(hwnd, -20, style | 0x80000 | 0x20)
        except Exception as e:
            print(f"Failed to set click-through: {e}")

        self.canvas = tk.Canvas(self.root, bg='white', highlightthickness=0, width=screen_w, height=screen_h)
        self.canvas.pack()

        self._update_particles()
        self.root.mainloop()

    def emit(self, x, y):
        """Add new particles at the given coordinates."""
        if not self.canvas:
            return
            
        for _ in range(3): # Emit a few particles per call
            color = random.choice(self.colors)
            size = random.randint(3, 8)
            dx = random.uniform(-2, 2)
            dy = random.uniform(-2, 2)
            life = 1.0 # Life from 1.0 down to 0
            
            # Use root.after to safely interact with the canvas from another thread
            self.root.after(0, self._create_particle, x, y, size, color, dx, dy, life)

    def _create_particle(self, x, y, size, color, dx, dy, life):
        p_id = self.canvas.create_oval(x-size, y-size, x+size, y+size, fill=color, outline="")
        self.particles.append({
            'id': p_id,
            'x': x,
            'y': y,
            'dx': dx,
            'dy': dy,
            'life': life,
            'size': size
        })

    def _update_particles(self):
        if not self.running:
            return

        new_particles = []
        for p in self.particles:
            p['life'] -= 0.05
            if p['life'] > 0:
                p['x'] += p['dx']
                p['y'] += p['dy']
                # Shrink and move
                self.canvas.move(p['id'], p['dx'], p['dy'])
                # Fading effect is harder with basic tkinter ovals, so we just shrink them
                current_size = p['size'] * p['life']
                self.canvas.coords(p['id'], p['x']-current_size, p['y']-current_size, p['x']+current_size, p['y']+current_size)
                new_particles.append(p)
            else:
                self.canvas.delete(p['id'])
        
        self.particles = new_particles
        self.root.after(30, self._update_particles)

    def stop(self):
        self.running = False
        if self.root:
            self.root.quit()
