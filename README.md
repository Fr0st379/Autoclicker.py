# 🖱️ Auto-Clicker & Key-Replicator Pro
 
Aplicación de escritorio con interfaz gráfica (Tkinter) para **automatizar clics del ratón** y **repetir secuencias de teclas**, todo controlable mediante atajos de teclado globales que puedes personalizar.
 
## ✨ Características
 
- **Auto-Clicker**
  - Elige el botón del ratón: izquierdo o derecho.
  - Intervalo entre clics configurable (por defecto `0.01` s).
  - Temporizador de uso: se detiene solo pasado un tiempo (`0` = infinito).
- **Replicador de teclas**
  - Graba una secuencia de teclas y la repite en bucle.
  - Intervalo entre pulsaciones configurable (por defecto `0.1` s).
  - Temporizador de uso (`0` = infinito).
  - Botón para limpiar la secuencia grabada.
- **Atajos globales personalizables**
  - Funcionan aunque la ventana no esté en primer plano.
  - Se pueden cambiar desde la pestaña de ajustes sin reiniciar el programa.
- Los hilos de clics y teclas son independientes de la interfaz, así que la ventana no se bloquea.
## 📋 Requisitos
 
- Python 3.8 o superior
- Tkinter (incluido con Python en Windows y macOS; en Linux: `sudo apt install python3-tk`)
- Librerías:
  - [`keyboard`](https://pypi.org/project/keyboard/)
  - [`pynput`](https://pypi.org/project/pynput/)
## 🚀 Instalación
 
```bash
git clone <URL-DEL-REPOSITORIO>
cd <carpeta-del-proyecto>
pip install keyboard pynput
```
 
## ▶️ Uso
 
```bash
python autoclicker.py
```
 
> Sustituye `autoclicker.py` por el nombre real de tu archivo.
 
En **Windows** suele funcionar sin permisos especiales. En **Linux**, la librería `keyboard` necesita ejecutarse como root (`sudo python autoclicker.py`). En **macOS** hay que conceder permisos de accesibilidad al terminal.
 
## ⌨️ Atajos por defecto
 
| Acción | Atajo |
|---|---|
| Iniciar Clicker | `Ctrl + Alt + Page Down` |
| Parar Clicker | `Ctrl + Alt + Page Up` |
| Iniciar Replicador | `Ctrl + Alt + F9` |
| Parar Replicador | `Ctrl + Alt + F10` |
 
Puedes cambiarlos en la pestaña **⚙️ Ajustes Atajos** usando el formato de la librería `keyboard`, por ejemplo: `f8`, `ctrl+shift+z`, `ctrl+alt+f9`. Pulsa **💾 Aplicar Todos los Atajos** para guardarlos.
 
## 🧭 Guía rápida
 
### Clicker
1. Abre la pestaña **🖱️ Clicker**.
2. Elige el botón del ratón, el intervalo y, si quieres, un temporizador.
3. Coloca el cursor donde quieras hacer clic y pulsa el atajo de inicio.
4. Para detenerlo, pulsa el atajo de parada.
### Replicador de teclas
1. Abre la pestaña **⌨️ Replicador Teclas**.
2. Pulsa **🔴 Grabar Teclas**, escribe la secuencia que quieras y pulsa **⏹️ Detener Grabación**.
3. Ajusta el intervalo y el temporizador.
4. Usa el atajo de inicio para lanzar la secuencia en bucle y el de parada para detenerla.
## ⚠️ Notas y limitaciones
 
- El Clicker y el Replicador **no pueden ejecutarse a la vez**: si uno está activo, el otro no arrancará.
- El Replicador no se inicia si no hay ninguna secuencia grabada.
- Al grabar, solo se guardan las pulsaciones (*key down*) y se repiten una a una; las combinaciones con modificadores (por ejemplo `Ctrl+C`) se guardarán como teclas separadas.
- Con intervalos muy bajos (`0.01` s o menos) el ritmo real depende de la velocidad de tu sistema.
- Usa esta herramienta de forma responsable: algunos juegos y servicios prohíben el uso de autoclickers y macros en sus términos de uso.
## 🛠️ Tecnologías
 
- [Python](https://www.python.org/)
- [Tkinter](https://docs.python.org/3/library/tkinter.html) – interfaz gráfica
- [keyboard](https://github.com/boppreh/keyboard) – atajos globales y control del teclado
- [pynput](https://github.com/moses-palmer/pynput) – control del ratón
