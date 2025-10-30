import tkinter as tk
from tkinter import colorchooser, ttk
import colorsys

class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Colour Converter")
        self.root.geometry("500x450")
        self.root.update_idletasks()
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        x = (screen_width - 500) // 2
        y = (screen_height - 450) // 2
        self.root.geometry(f"500x450+{x}+{y}")


        self.r = tk.IntVar(value=0)
        self.g = tk.IntVar(value=0)
        self.b = tk.IntVar(value=0)
        
        self.c = tk.DoubleVar(value=0)
        self.m = tk.DoubleVar(value=0)
        self.y = tk.DoubleVar(value=0)
        self.k = tk.DoubleVar(value=0)
        
        self.h = tk.DoubleVar(value=0)
        self.l = tk.DoubleVar(value=0)
        self.s = tk.DoubleVar(value=0)
        
        self.hex_color = tk.StringVar(value="#000000")
        
        self.setup_ui()
        self.update_from_rgb()
    
    def setup_ui(self):
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        
        color_display_frame = ttk.LabelFrame(main_frame, padding="10")
        color_display_frame.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))
        
        self.color_canvas = tk.Canvas(color_display_frame, width=200, height=50, bg="#000000")
        self.color_canvas.grid(row=0, column=0, padx=(0, 10))
        
        hex_frame = ttk.Frame(color_display_frame)
        hex_frame.grid(row=0, column=1, sticky=(tk.W, tk.E))
        
        ttk.Label(hex_frame, text="HEX:").grid(row=0, column=0, sticky=tk.W)
        hex_entry = ttk.Entry(hex_frame, textvariable=self.hex_color, width=10)
        hex_entry.grid(row=0, column=1, padx=(5, 0))
        hex_entry.bind('<Return>', self.update_from_hex)
        
        ttk.Button(hex_frame, text="Colour Palette", command=self.choose_color).grid(row=0, column=2, padx=(10, 0))
        
        self.create_rgb_panel(main_frame)
        
        self.create_cmyk_panel(main_frame)
        
        self.create_hls_panel(main_frame)
    
    def create_rgb_panel(self, parent):
        rgb_frame = ttk.LabelFrame(parent, text="RGB", padding="10")
        rgb_frame.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), padx=(0, 5), pady=(0, 10))
        
        ttk.Label(rgb_frame, text="Red:").grid(row=0, column=0, sticky=tk.W)
        r_entry = ttk.Entry(rgb_frame, textvariable=self.r, width=5)
        r_entry.grid(row=0, column=1, padx=(5, 0))
        r_entry.bind('<Return>', self.update_from_rgb)
        
        r_scale = ttk.Scale(rgb_frame, from_=0, to=255, variable=self.r, orient=tk.HORIZONTAL, command=self.on_rgb_scale_change)
        r_scale.grid(row=0, column=2, sticky=(tk.W, tk.E), padx=(10, 0))
        
        ttk.Label(rgb_frame, text="Green:").grid(row=1, column=0, sticky=tk.W, pady=(5, 0))
        g_entry = ttk.Entry(rgb_frame, textvariable=self.g, width=5)
        g_entry.grid(row=1, column=1, padx=(5, 0), pady=(5, 0))
        g_entry.bind('<Return>', self.update_from_rgb)
        
        g_scale = ttk.Scale(rgb_frame, from_=0, to=255, variable=self.g, orient=tk.HORIZONTAL, command=self.on_rgb_scale_change)
        g_scale.grid(row=1, column=2, sticky=(tk.W, tk.E), padx=(10, 0), pady=(5, 0))
        
        ttk.Label(rgb_frame, text="Blue:").grid(row=2, column=0, sticky=tk.W, pady=(5, 0))
        b_entry = ttk.Entry(rgb_frame, textvariable=self.b, width=5)
        b_entry.grid(row=2, column=1, padx=(5, 0), pady=(5, 0))
        b_entry.bind('<Return>', self.update_from_rgb)
        
        b_scale = ttk.Scale(rgb_frame, from_=0, to=255, variable=self.b, orient=tk.HORIZONTAL, command=self.on_rgb_scale_change)
        b_scale.grid(row=2, column=2, sticky=(tk.W, tk.E), padx=(10, 0), pady=(5, 0))
        
        rgb_frame.columnconfigure(2, weight=1)
    
    def create_cmyk_panel(self, parent):
        cmyk_frame = ttk.LabelFrame(parent, text="CMYK", padding="10")
        cmyk_frame.grid(row=1, column=1, sticky=(tk.W, tk.E, tk.N, tk.S), padx=(5, 0), pady=(0, 10))
        
        ttk.Label(cmyk_frame, text="Cyan:").grid(row=0, column=0, sticky=tk.W)
        c_entry = ttk.Entry(cmyk_frame, textvariable=self.c, width=5)
        c_entry.grid(row=0, column=1, padx=(5, 0))
        c_entry.bind('<Return>', self.update_from_cmyk)
        
        c_scale = ttk.Scale(cmyk_frame, from_=0, to=100, variable=self.c, orient=tk.HORIZONTAL, command=self.on_cmyk_scale_change)
        c_scale.grid(row=0, column=2, sticky=(tk.W, tk.E), padx=(10, 0))
        
        ttk.Label(cmyk_frame, text="Magenta:").grid(row=1, column=0, sticky=tk.W, pady=(5, 0))
        m_entry = ttk.Entry(cmyk_frame, textvariable=self.m, width=5)
        m_entry.grid(row=1, column=1, padx=(5, 0), pady=(5, 0))
        m_entry.bind('<Return>', self.update_from_cmyk)
        
        m_scale = ttk.Scale(cmyk_frame, from_=0, to=100, variable=self.m, orient=tk.HORIZONTAL, command=self.on_cmyk_scale_change)
        m_scale.grid(row=1, column=2, sticky=(tk.W, tk.E), padx=(10, 0), pady=(5, 0))
        
        ttk.Label(cmyk_frame, text="Yellow:").grid(row=2, column=0, sticky=tk.W, pady=(5, 0))
        y_entry = ttk.Entry(cmyk_frame, textvariable=self.y, width=5)
        y_entry.grid(row=2, column=1, padx=(5, 0), pady=(5, 0))
        y_entry.bind('<Return>', self.update_from_cmyk)
        
        y_scale = ttk.Scale(cmyk_frame, from_=0, to=100, variable=self.y, orient=tk.HORIZONTAL, command=self.on_cmyk_scale_change)
        y_scale.grid(row=2, column=2, sticky=(tk.W, tk.E), padx=(10, 0), pady=(5, 0))
        
        ttk.Label(cmyk_frame, text="Black:").grid(row=3, column=0, sticky=tk.W, pady=(5, 0))
        k_entry = ttk.Entry(cmyk_frame, textvariable=self.k, width=5)
        k_entry.grid(row=3, column=1, padx=(5, 0), pady=(5, 0))
        k_entry.bind('<Return>', self.update_from_cmyk)
        
        k_scale = ttk.Scale(cmyk_frame, from_=0, to=100, variable=self.k, orient=tk.HORIZONTAL, command=self.on_cmyk_scale_change)
        k_scale.grid(row=3, column=2, sticky=(tk.W, tk.E), padx=(10, 0), pady=(5, 0))
        
        cmyk_frame.columnconfigure(2, weight=1)
    
    def create_hls_panel(self, parent):
        hls_frame = ttk.LabelFrame(parent, text="HLS", padding="10")
        hls_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        
        ttk.Label(hls_frame, text="Hue:").grid(row=0, column=0, sticky=tk.W)
        h_entry = ttk.Entry(hls_frame, textvariable=self.h, width=5)
        h_entry.grid(row=0, column=1, padx=(5, 0))
        h_entry.bind('<Return>', self.update_from_hls)
        
        h_scale = ttk.Scale(hls_frame, from_=0, to=360, variable=self.h, orient=tk.HORIZONTAL, command=self.on_hls_scale_change)
        h_scale.grid(row=0, column=2, sticky=(tk.W, tk.E), padx=(10, 0))
        
        ttk.Label(hls_frame, text="Lightness:").grid(row=1, column=0, sticky=tk.W, pady=(5, 0))
        l_entry = ttk.Entry(hls_frame, textvariable=self.l, width=5)
        l_entry.grid(row=1, column=1, padx=(5, 0), pady=(5, 0))
        l_entry.bind('<Return>', self.update_from_hls)
        
        l_scale = ttk.Scale(hls_frame, from_=0, to=100, variable=self.l, orient=tk.HORIZONTAL, command=self.on_hls_scale_change)
        l_scale.grid(row=1, column=2, sticky=(tk.W, tk.E), padx=(10, 0), pady=(5, 0))
        
        ttk.Label(hls_frame, text="Saturation:").grid(row=2, column=0, sticky=tk.W, pady=(5, 0))
        s_entry = ttk.Entry(hls_frame, textvariable=self.s, width=5)
        s_entry.grid(row=2, column=1, padx=(5, 0), pady=(5, 0))
        s_entry.bind('<Return>', self.update_from_hls)
        
        s_scale = ttk.Scale(hls_frame, from_=0, to=100, variable=self.s, orient=tk.HORIZONTAL, command=self.on_hls_scale_change)
        s_scale.grid(row=2, column=2, sticky=(tk.W, tk.E), padx=(10, 0), pady=(5, 0))
        
        hls_frame.columnconfigure(2, weight=1)
    
    def choose_color(self):
        color = colorchooser.askcolor(initialcolor=self.hex_color.get())[1]
        if color:
            self.hex_color.set(color)
            self.update_from_hex()
    
    def update_color_display(self):
        self.color_canvas.config(bg=self.hex_color.get())
    
    def rgb_to_hex(self, r, g, b):
        return f"#{r:02x}{g:02x}{b:02x}".upper()
    
    def hex_to_rgb(self, hex_color):
        hex_color = hex_color.lstrip('#')
        return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))
    
    def rgb_to_cmyk(self, r, g, b):
        if (r, g, b) == (0, 0, 0):
            return 0, 0, 0, 100
        
        r_norm = r / 255
        g_norm = g / 255
        b_norm = b / 255
        
        k = 1 - max(r_norm, g_norm, b_norm)
        c = (1 - r_norm - k) / (1 - k)
        m = (1 - g_norm - k) / (1 - k)
        y = (1 - b_norm - k) / (1 - k)
        
        return (round(c * 100, 2), round(m * 100, 2), 
                round(y * 100, 2), round(k * 100, 2))
    
    def cmyk_to_rgb(self, c, m, y, k):
        c = c / 100
        m = m / 100
        y = y / 100
        k = k / 100
        
        r = 255 * (1 - c) * (1 - k)
        g = 255 * (1 - m) * (1 - k)
        b = 255 * (1 - y) * (1 - k)
        
        return (round(r), round(g), round(b))
    
    def rgb_to_hls(self, r, g, b):
        r_norm = r / 255
        g_norm = g / 255
        b_norm = b / 255
        
        h, l, s = colorsys.rgb_to_hls(r_norm, g_norm, b_norm)
        
        return (round(h * 360, 2), round(l * 100, 2), round(s * 100, 2))
    
    def hls_to_rgb(self, h, l, s):
        h_norm = h / 360
        l_norm = l / 100
        s_norm = s / 100
        
        r, g, b = colorsys.hls_to_rgb(h_norm, l_norm, s_norm)
        
        return (round(r * 255), round(g * 255), round(b * 255))
    
    def update_from_rgb(self, event=None):
        r, g, b = self.r.get(), self.g.get(), self.b.get()
        
        self.hex_color.set(self.rgb_to_hex(r, g, b))
        
        c, m, y, k = self.rgb_to_cmyk(r, g, b)
        self.c.set(c)
        self.m.set(m)
        self.y.set(y)
        self.k.set(k)
        
        h, l, s = self.rgb_to_hls(r, g, b)
        self.h.set(h)
        self.l.set(l)
        self.s.set(s)
        
        self.update_color_display()
    
    def update_from_cmyk(self, event=None):
        c, m, y, k = self.c.get(), self.m.get(), self.y.get(), self.k.get()
        
        r, g, b = self.cmyk_to_rgb(c, m, y, k)
        self.r.set(r)
        self.g.set(g)
        self.b.set(b)
        
        self.hex_color.set(self.rgb_to_hex(r, g, b))
        
        h, l, s = self.rgb_to_hls(r, g, b)
        self.h.set(h)
        self.l.set(l)
        self.s.set(s)
        
        self.update_color_display()
    
    def update_from_hls(self, event=None):
        h, l, s = self.h.get(), self.l.get(), self.s.get()
        
        r, g, b = self.hls_to_rgb(h, l, s)
        self.r.set(r)
        self.g.set(g)
        self.b.set(b)
        
        self.hex_color.set(self.rgb_to_hex(r, g, b))
        
        c, m, y, k = self.rgb_to_cmyk(r, g, b)
        self.c.set(c)
        self.m.set(m)
        self.y.set(y)
        self.k.set(k)
        
        self.update_color_display()
    
    def update_from_hex(self, event=None):
        hex_color = self.hex_color.get()
        try:
            r, g, b = self.hex_to_rgb(hex_color)
            
            self.r.set(r)
            self.g.set(g)
            self.b.set(b)
            
            c, m, y, k = self.rgb_to_cmyk(r, g, b)
            self.c.set(c)
            self.m.set(m)
            self.y.set(y)
            self.k.set(k)
            
            h, l, s = self.rgb_to_hls(r, g, b)
            self.h.set(h)
            self.l.set(l)
            self.s.set(s)
            
            self.update_color_display()
        except ValueError:
            pass
    
    def on_rgb_scale_change(self, value):
        self.r.set(round(self.r.get()))
        self.g.set(round(self.g.get()))
        self.b.set(round(self.b.get()))
        self.update_from_rgb()

    def on_cmyk_scale_change(self, value):
        self.c.set(round(self.c.get()))
        self.m.set(round(self.m.get()))
        self.y.set(round(self.y.get()))
        self.k.set(round(self.k.get()))
        self.update_from_cmyk()

    def on_hls_scale_change(self, value):
        self.h.set(round(self.h.get()))
        self.l.set(round(self.l.get()))
        self.s.set(round(self.s.get()))
        self.update_from_hls()

if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    root.mainloop()