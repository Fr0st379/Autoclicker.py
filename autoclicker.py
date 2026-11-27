import time
import threading
import tkinter as tk
from tkinter import ttk, messagebox
import keyboard  
from pynput import mouse

class AutoClickerPro:
    def __init__(self, root):
        self.root = root
        self.root.title("Auto-Clicker & Key-Replicator Pro")
        self.root.geometry("480x560")
        self.root.resizable(False, False)

        # --- VARIABLES DE CONTROL ---
        self.clicking = False
        self.replicating = False
        self.program_running = True
        self.mouse_controller = mouse.Controller()
        
        # Atajos por defecto para el CLICKER
        self.click_start = "ctrl+alt+page down"
        self.click_stop = "ctrl+alt+page up"
        
        # Atajos por defecto para el REPLICADOR (¡NUEVO!)
        self.key_start = "ctrl+alt+f9"
        self.key_stop = "ctrl+alt+f10"
        
        # Almacén de teclas grabadas
        self.recorded_keys = []

        # --- INTERFAZ GRÁFICA (GUI) ---
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(fill="both", expand=True, padx=10, pady=10)

        # Pestañas
        self.tab_clicker = ttk.Frame(self.notebook)
        self.tab_keys = ttk.Frame(self.notebook)
        self.tab_settings = ttk.Frame(self.notebook)
        
        self.notebook.add(self.tab_clicker, text="🖱️ Clicker")
        self.notebook.add(self.tab_keys, text="⌨️ Replicador Teclas")
        self.notebook.add(self.tab_settings, text="⚙️ Ajustes Atajos")

        self.setup_tab_clicker()
        self.setup_tab_keys()
        self.setup_tab_settings()

        # --- INICIAR ESCUCHAS EN SEGUNDO PLANO ---
        threading.Thread(target=self.click_worker, daemon=True).start()
        threading.Thread(target=self.key_worker, daemon=True).start()
        self.update_hotkeys()

        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)

    # ==========================================
    # PESTAÑA 1: CONFIGURACIÓN DEL CLICKER
    # ==========================================
    def setup_tab_clicker(self):
        ttk.Label(self.tab_clicker, text="Botón del Ratón:", font=("Arial", 10, "bold")).pack(pady=5)
        self.btn_var = tk.StringVar(value="Izquierdo")
        ttk.Combobox(self.tab_clicker, textvariable=self.btn_var, values=["Izquierdo", "Derecho"], state="readonly", width=15).pack()

        ttk.Label(self.tab_clicker, text="Intervalo entre clics en segundos (Sugerido: 0.01):", font=("Arial", 10, "bold")).pack(pady=8)
        self.interval_var = tk.StringVar(value="0.01")
        ttk.Entry(self.tab_clicker, textvariable=self.interval_var, width=10, justify="center").pack()

        ttk.Label(self.tab_clicker, text="Temporizador de uso (segundos, 0 = infinito):", font=("Arial", 10, "bold")).pack(pady=8)
        self.time_var = tk.StringVar(value="0")
        ttk.Entry(self.tab_clicker, textvariable=self.time_var, width=10, justify="center").pack()

        self.lbl_status = ttk.Label(self.tab_clicker, text="ESTADO: DETENIDO", font=("Arial", 12, "bold"), foreground="red")
        self.lbl_status.pack(pady=15)
        
        self.lbl_shortcut_info = ttk.Label(self.tab_clicker, text="", font=("Arial", 9, "italic"))
        self.lbl_shortcut_info.pack(pady=5)

    # ==========================================
    # PESTAÑA 2: REPLICADOR DE TECLADO
    # ==========================================
    def setup_tab_keys(self):
        ttk.Label(self.tab_keys, text="Grabadora de secuencias de teclado", font=("Arial", 11, "bold")).pack(pady=5)
        
        frame_btn_record = ttk.Frame(self.tab_keys)
        frame_btn_record.pack(pady=5)
        self.btn_record = ttk.Button(frame_btn_record, text="🔴 Grabar Teclas", command=self.toggle_recording)
        self.btn_record.grid(row=0, column=0, padx=5)
        ttk.Button(frame_btn_record, text="🗑️ Limpiar", command=self.clear_recorded_keys).grid(row=0, column=1, padx=5)

        self.txt_recorded = tk.Text(self.tab_keys, height=4, width=45, state="disabled", bg="#f0f0f0")
        self.txt_recorded.pack(pady=5)

        ttk.Label(self.tab_keys, text="Intervalo entre repeticiones (segundos):", font=("Arial", 9, "bold")).pack(pady=2)
        self.key_interval_var = tk.StringVar(value="0.1")
        ttk.Entry(self.tab_keys, textvariable=self.key_interval_var, width=10, justify="center").pack()

        ttk.Label(self.tab_keys, text="Temporizador de uso (segundos, 0 = infinito):", font=("Arial", 9, "bold")).pack(pady=2)
        self.key_time_var = tk.StringVar(value="0")
        ttk.Entry(self.tab_keys, textvariable=self.key_time_var, width=10, justify="center").pack()

        self.lbl_status_keys = ttk.Label(self.tab_keys, text="REPLICADOR: DETENIDO", font=("Arial", 11, "bold"), foreground="red")
        self.lbl_status_keys.pack(pady=10)
        
        self.lbl_shortcut_keys_info = ttk.Label(self.tab_keys, text="", font=("Arial", 9, "italic"))
        self.lbl_shortcut_keys_info.pack(pady=5)

    # ==========================================
    # PESTAÑA 3: AJUSTES DE ATAJOS DINÁMICOS
    # ==========================================
    def setup_tab_settings(self):
        ttk.Label(self.tab_settings, text="Modificar Atajos de Teclado", font=("Arial", 11, "bold")).pack(pady=5)
        ttk.Label(self.tab_settings, text="Formato: ctrl+alt+f9, f8, ctrl+shift+z, etc.").pack(pady=5)

        # --- SECCIÓN CLICKER ---
        label_frame_clicker = ttk.LabelFrame(self.tab_settings, text=" Atajos del Clicker (Ratón) ")
        label_frame_clicker.pack(pady=5, fill="x", padx=15)

        frame_c_start = ttk.Frame(label_frame_clicker)
        frame_c_start.pack(pady=5, fill="x", padx=5)
        ttk.Label(frame_c_start, text="Iniciar Clicker:", width=15).grid(row=0, column=0, sticky="w")
        self.entry_click_start = ttk.Entry(frame_c_start, width=25)
        self.entry_click_start.insert(0, self.click_start)
        self.entry_click_start.grid(row=0, column=1)

        frame_c_stop = ttk.Frame(label_frame_clicker)
        frame_c_stop.pack(pady=5, fill="x", padx=5)
        ttk.Label(frame_c_stop, text="Parar Clicker:", width=15).grid(row=0, column=0, sticky="w")
        self.entry_click_stop = ttk.Entry(frame_c_stop, width=25)
        self.entry_click_stop.insert(0, self.click_stop)
        self.entry_click_stop.grid(row=0, column=1)

        # --- SECCIÓN REPLICADOR (¡NUEVO!) ---
        label_frame_keys = ttk.LabelFrame(self.tab_settings, text=" Atajos del Replicador (Teclado) ")
        label_frame_keys.pack(pady=10, fill="x", padx=15)

        frame_k_start = ttk.Frame(label_frame_keys)
        frame_k_start.pack(pady=5, fill="x", padx=5)
        ttk.Label(frame_k_start, text="Iniciar Replicador:", width=15).grid(row=0, column=0, sticky="w")
        self.entry_key_start = ttk.Entry(frame_k_start, width=25)
        self.entry_key_start.insert(0, self.key_start)
        self.entry_key_start.grid(row=0, column=1)

        frame_k_stop = ttk.Frame(label_frame_keys)
        frame_k_stop.pack(pady=5, fill="x", padx=5)
        ttk.Label(frame_k_stop, text="Parar Replicador:", width=15).grid(row=0, column=0, sticky="w")
        self.entry_key_stop = ttk.Entry(frame_k_stop, width=25)
        self.entry_key_stop.insert(0, self.key_stop)
        self.entry_key_stop.grid(row=0, column=1)

        # Botón para guardar todos los cambios
        ttk.Button(self.tab_settings, text="💾 Aplicar Todos los Atajos", command=self.apply_new_shortcuts).pack(pady=15)

    # ==========================================
    # LÓGICA DE REGISTRO DE HOTKEYS
    # ==========================================
    def update_hotkeys(self):
        try:
            keyboard.unhook_all_hotkeys()
        except:
            pass
        
        # Registrar atajos de clics
        keyboard.add_hotkey(self.click_start, self.start_clicking)
        keyboard.add_hotkey(self.click_stop, self.stop_clicking)
        
        # Registrar atajos de teclas (¡NUEVO!)
        keyboard.add_hotkey(self.key_start, self.start_replicating)
        keyboard.add_hotkey(self.key_stop, self.stop_replicating)
        
        # Actualizar textos informativos de las pestañas
        self.lbl_shortcut_info.config(text=f"Iniciar: {self.click_start.upper()}  |  Parar: {self.click_stop.upper()}")
        self.lbl_shortcut_keys_info.config(text=f"Iniciar: {self.key_start.upper()}  |  Parar: {self.key_stop.upper()}")

    def apply_new_shortcuts(self):
        # Capturar entradas limpias
        c_start = self.entry_click_start.get().strip().lower()
        c_stop = self.entry_click_stop.get().strip().lower()
        k_start = self.entry_key_start.get().strip().lower()
        k_stop = self.entry_key_stop.get().strip().lower()
        
        if not all([c_start, c_stop, k_start, k_stop]):
            messagebox.showerror("Error", "Ningún campo de atajo puede quedar vacío.")
            return
            
        # Asignar nuevas variables
        self.click_start = c_start
        self.click_stop = c_stop
        self.key_start = k_start
        self.key_stop = k_stop
        
        self.update_hotkeys()
        messagebox.showinfo("Éxito", "Todos los atajos se han actualizado correctamente.")

    # ==========================================
    # LÓGICA DE ACCIÓN DEL CLICKER
    # ==========================================
    def start_clicking(self):
        if not self.clicking and not self.replicating:
            try:
                self.click_delay = float(self.interval_var.get())
                self.click_duration = float(self.time_var.get())
            except ValueError:
                messagebox.showerror("Error", "Revisa que los intervalos del Clicker sean números válidos.")
                return
            self.clicking = True
            self.lbl_status.config(text="ESTADO: HACIENDO CLICKS...", foreground="green")

    def stop_clicking(self):
        if self.clicking:
            self.clicking = False
            self.lbl_status.config(text="ESTADO: DETENIDO", foreground="red")

    def click_worker(self):
        while self.program_running:
            if self.clicking:
                target_button = mouse.Button.left if self.btn_var.get() == "Izquierdo" else mouse.Button.right
                start_time = time.time()
                while self.clicking:
                    self.mouse_controller.click(target_button)
                    time.sleep(self.click_delay)
                    if self.click_duration > 0 and (time.time() - start_time) >= self.click_duration:
                        self.stop_clicking()
                        break
            time.sleep(0.1)

    # ==========================================
    # LÓGICA DEL REPLICADOR DE TECLADO
    # ==========================================
    def toggle_recording(self):
        if self.btn_record["text"] == "🔴 Grabar Teclas":
            self.recorded_keys = []
            self.btn_record.config(text="⏹️ Detener Grabación")
            keyboard.start_recording()
        else:
            self.btn_record.config(text="🔴 Grabar Teclas")
            recording = keyboard.stop_recording()
            self.recorded_keys = [event.name for event in recording if event.event_type == "down"]
            
            self.txt_recorded.config(state="normal")
            self.txt_recorded.delete("1.0", tk.END)
            self.txt_recorded.insert("1.0", ", ".join(self.recorded_keys))
            self.txt_recorded.config(state="disabled")

    def clear_recorded_keys(self):
        self.recorded_keys = []
        self.txt_recorded.config(state="normal")
        self.txt_recorded.delete("1.0", tk.END)
        self.txt_recorded.config(state="disabled")

    def start_replicating(self):
        if not self.recorded_keys:
            return  # Evita activarlo por error global si no hay nada grabado
        if not self.replicating and not self.clicking:
            try:
                self.key_delay = float(self.key_interval_var.get())
                self.key_duration = float(self.key_time_var.get())
            except ValueError:
                messagebox.showerror("Error", "Revisa que los intervalos del Replicador sean números válidos.")
                return
            self.replicating = True
            self.lbl_status_keys.config(text="REPLICADOR: ENVIANDO TECLAS...", foreground="green")

    def stop_replicating(self):
        if self.replicating:
            self.replicating = False
            self.lbl_status_keys.config(text="REPLICADOR: DETENIDO", foreground="red")

    def key_worker(self):
        while self.program_running:
            if self.replicating:
                start_time = time.time()
                while self.replicating:
                    for key in self.recorded_keys:
                        if not self.replicating: break
                        keyboard.press_and_release(key)
                        time.sleep(self.key_delay)
                    
                    if self.key_duration > 0 and (time.time() - start_time) >= self.key_duration:
                        self.stop_replicating()
                        break
            time.sleep(0.1)

    def on_closing(self):
        self.program_running = False
        self.clicking = False
        self.replicating = False
        self.root.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = AutoClickerPro(root)
    root.mainloop()