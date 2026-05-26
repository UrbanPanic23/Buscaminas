import os
import tkinter as tk
from tkinter import font
from PIL import Image, ImageTk
from game_logic import Board

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ASSETS_DIR = os.path.join(BASE_DIR, "assets")

COLOR_FONDO = "#2d2d2d"
COLOR_MENU = "#3a3a3a"
COLOR_BG_VICTORY = "#064e3b"
COLOR_BG_DEFEAT = "#7f1d1d"

def centrar_ventana(ventana, ancho, alto):
    ventana.update_idletasks()
    x = (ventana.winfo_screenwidth() // 2) - (ancho // 2)
    y = (ventana.winfo_screenheight() // 2) - (alto // 2)
    ventana.geometry(f"{ancho}x{alto}+{x}+{y}")

class AssetCache:
    def __init__(self):
        self._cache = {}

    def _cargar(self, ruta, size=None):
        key = (ruta, size)
        if key in self._cache:
            return self._cache[key]
        img = Image.open(os.path.join(ASSETS_DIR, ruta))
        if size:
            img = img.resize(size, Image.NEAREST)
        tk_img = ImageTk.PhotoImage(img)
        self._cache[key] = tk_img
        return tk_img

    def cubierta(self, size=None):
        return self._cargar("covered.png", size)

    def descubierta(self, size=None):
        return self._cargar("discovered.png", size)

    def mina(self, size=None):
        return self._cargar("mine.png", size)

    def bandera(self, size=None):
        return self._cargar("flag.png", size)

    def numero(self, n, size=None):
        return self._cargar(f"numbers/{n}.png", size)

    def btn_iniciar(self):
        return self._cargar("buttons/iniciar.png")

    def btn_reintentar(self):
        return self._cargar("buttons/reintentar.png")

    def btn_salir(self):
        return self._cargar("buttons/salir.png")

    def btn_volver(self):
        return self._cargar("buttons/volver.png")

    def banner_victoria(self):
        return self._cargar("victory/banner.png")

    def banner_derrota(self):
        return self._cargar("defeat/banner.png")

class BuscaminasApp:
    def __init__(self):
        self.board = Board("nivel1")
        self.tiempo_restante = 120
        self.timer_id = None
        self.assets = AssetCache()
        self.cell_size = None

        self.ventana = tk.Tk()
        self.ventana.title("Buscaminas Pixel")
        self.ventana.configure(bg=COLOR_FONDO)
        self.ventana.resizable(False, False)

        self.frame_actual = None
        self._mostrar_menu()

    def _limpiar(self):
        if self.timer_id:
            self.ventana.after_cancel(self.timer_id)
            self.timer_id = None
        if self.frame_actual:
            self.frame_actual.destroy()
            self.frame_actual = None

    def _calcular_cell_size(self):
        max_visible = 700
        cols = self.board.columnas
        rows = self.board.filas
        size = min(64, max(24, (max_visible - cols) // cols))
        size = min(size, (max_visible - rows) // rows)
        size = max(24, min(64, size))
        return size // 2

    def _mostrar_menu(self):
        self._limpiar()
        centrar_ventana(self.ventana, 500, 480)
        frame = tk.Frame(self.ventana, bg=COLOR_FONDO)
        frame.pack(expand=True, fill=tk.BOTH, padx=60, pady=60)
        self.frame_actual = frame

        tk.Label(frame, text="BUSCAMINAS", font=font.Font(family="Arial", size=36, weight="bold"),
                 bg=COLOR_FONDO, fg="#ffffff").pack(pady=(0, 10))

        preview = tk.Frame(frame, bg=COLOR_FONDO)
        preview.pack(pady=(0, 30))
        for asset in ["covered.png", "mine.png", "flag.png"]:
            p_img = Image.open(os.path.join(ASSETS_DIR, asset)).resize((48, 48), Image.NEAREST)
            p_tk = ImageTk.PhotoImage(p_img)
            lbl = tk.Label(preview, image=p_tk, bg=COLOR_FONDO)
            lbl.image = p_tk
            lbl.pack(side=tk.LEFT, padx=8)

        btn_img = self.assets.btn_iniciar()
        btn = tk.Label(frame, image=btn_img, bg=COLOR_FONDO, cursor="hand2")
        btn.image = btn_img
        btn.pack(pady=5)
        btn.bind("<Button-1>", lambda e: self._mostrar_dificultad())

        btn_salir_img = self.assets.btn_salir()
        btn_salir = tk.Label(frame, image=btn_salir_img, bg=COLOR_FONDO, cursor="hand2")
        btn_salir.image = btn_salir_img
        btn_salir.pack(pady=5)
        btn_salir.bind("<Button-1>", lambda e: self.ventana.destroy())

    def _mostrar_dificultad(self):
        self._limpiar()
        centrar_ventana(self.ventana, 500, 420)
        frame = tk.Frame(self.ventana, bg=COLOR_FONDO)
        frame.pack(expand=True, fill=tk.BOTH, padx=60, pady=50)
        self.frame_actual = frame

        tk.Label(frame, text="Seleccionar Dificultad", font=font.Font(family="Arial", size=18, weight="bold"),
                 bg=COLOR_FONDO, fg="#ffffff").pack(pady=(0, 25))

        niveles = [("nivel1", "NIVEL 1 (6x6)"),
                   ("nivel2", "NIVEL 2 (12x12)"),
                   ("nivel3", "NIVEL 3 (18x18)")]
        for clave, label in niveles:
            tarjeta = tk.Frame(frame, bg=COLOR_MENU, bd=2, relief=tk.FLAT, padx=20, pady=12, cursor="hand2")
            tarjeta.pack(fill=tk.X, pady=5)
            tarjeta.bind("<Button-1>", lambda e, c=clave: self._iniciar_partida(c))
            tarjeta.bind("<Enter>", lambda e, t=tarjeta: t.configure(bg="#4a4a4a"))
            tarjeta.bind("<Leave>", lambda e, t=tarjeta: t.configure(bg=COLOR_MENU))
            cfg = Board.DIFICULTADES[clave]
            tk.Label(tarjeta, text=label, font=font.Font(family="Arial", size=13, weight="bold"),
                     bg=COLOR_MENU, fg="#ffffff").pack(anchor="w")
            tk.Label(tarjeta, text=f"Minas: {cfg['minas']}  |  Tiempo: {cfg['tiempo']}s",
                     font=font.Font(family="Arial", size=10),
                     bg=COLOR_MENU, fg="#aaaaaa").pack(anchor="w")
            for widget in tarjeta.winfo_children():
                widget.bind("<Button-1>", lambda e, c=clave: self._iniciar_partida(c))

        btn_volver_img = self.assets.btn_volver()
        btn_volver = tk.Label(frame, image=btn_volver_img, bg=COLOR_FONDO, cursor="hand2")
        btn_volver.image = btn_volver_img
        btn_volver.pack(pady=(15, 0))
        btn_volver.bind("<Button-1>", lambda e: self._mostrar_menu())

    def _iniciar_partida(self, dificultad):
        self.board.reiniciar(dificultad)
        self.tiempo_restante = self.board.tiempo_limite
        self.cell_size = self._calcular_cell_size()
        self._mostrar_juego()

    def _mostrar_juego(self):
        self._limpiar()
        ancho_tablero = self.board.columnas * (self.cell_size + 2) + 60
        alto_tablero = self.board.filas * (self.cell_size + 2) + 130
        centrar_ventana(self.ventana, ancho_tablero, alto_tablero)

        frame = tk.Frame(self.ventana, bg=COLOR_FONDO)
        frame.pack(expand=True, fill=tk.BOTH)
        self.frame_actual = frame

        barra = tk.Frame(frame, bg=COLOR_MENU, height=45)
        barra.pack(fill=tk.X)
        barra.pack_propagate(False)

        self.label_minas = tk.Label(barra, text=f"MINAS: {self.board.minas_restantes()}",
                                     font=font.Font(family="Arial", size=11, weight="bold"),
                                     bg=COLOR_MENU, fg="#eab308")
        self.label_minas.pack(side=tk.LEFT, padx=15)

        self.label_tiempo = tk.Label(barra, text=f"TIEMPO: {self.tiempo_restante}",
                                      font=font.Font(family="Arial", size=11, weight="bold"),
                                      bg=COLOR_MENU, fg="#ffffff")
        self.label_tiempo.pack(side=tk.RIGHT, padx=15)

        frame_tablero = tk.Frame(frame, bg=COLOR_FONDO)
        frame_tablero.pack(expand=True, pady=10)

        self.botones = {}
        self._crear_botones(frame_tablero)
        self.primer_clic = True
        self._iniciar_timer()

    def _crear_botones(self, frame):
        for widget in frame.winfo_children():
            widget.destroy()
        self.botones.clear()

        cs = self.cell_size
        cubierta_img = self.assets.cubierta((cs, cs))
        descubierta_img = self.assets.descubierta((cs, cs))

        for f in range(self.board.filas):
            for c in range(self.board.columnas):
                btn = tk.Label(frame, image=cubierta_img, bg=COLOR_FONDO, cursor="hand2")
                btn.grid(row=f, column=c, padx=1, pady=1)
                btn.image_cubierta = cubierta_img
                btn.image_descubierta = descubierta_img
                btn.bind("<Button-1>", lambda e, _f=f, _c=c: self._click_izquierdo(_f, _c))
                btn.bind("<Button-3>", lambda e, _f=f, _c=c: self._click_derecho(_f, _c))
                self.botones[(f, c)] = btn

    def _click_izquierdo(self, fila, col):
        if self.board.juego_terminado:
            return
        if self.primer_clic:
            self.board.colocar_minas(fila, col)
            self.primer_clic = False

        resultado = self.board.destapar(fila, col)
        self._actualizar_tablero()

        if resultado == "perdiste":
            self._detener_timer()
            self.ventana.after(500, self._mostrar_derrota)
        elif resultado == "ganaste":
            self._detener_timer()
            self.ventana.after(500, self._mostrar_victoria)

    def _click_derecho(self, fila, col):
        if self.board.juego_terminado:
            return
        if self.primer_clic:
            return
        self.board.toggle_bandera(fila, col)
        self._actualizar_tablero()

    def _actualizar_tablero(self):
        cs = self.cell_size
        for f in range(self.board.filas):
            for c in range(self.board.columnas):
                btn = self.botones[(f, c)]
                if self.board.bandera[f][c]:
                    img = self.assets.bandera((cs, cs))
                    btn.configure(image=img)
                    btn.image = img
                elif self.board.estado[f][c] == Board.CUBIERTA:
                    btn.configure(image=btn.image_cubierta)
                    btn.image = btn.image_cubierta
                else:
                    tipo = self.board.tipo[f][c]
                    if tipo == Board.MINA:
                        img = self.assets.mina((cs, cs))
                    elif tipo == Board.VACIA:
                        img = btn.image_descubierta
                    else:
                        img = self.assets.numero(tipo, (cs, cs))
                    btn.configure(image=img)
                    btn.image = img
        self.label_minas.config(text=f"MINAS: {self.board.minas_restantes()}")

    def _iniciar_timer(self):
        self.timer_id = self.ventana.after(1000, self._tick_timer)

    def _tick_timer(self):
        if self.board.juego_terminado:
            return
        self.tiempo_restante -= 1
        self.label_tiempo.config(text=f"TIEMPO: {self.tiempo_restante}")
        if self.tiempo_restante <= 0:
            self.board._revelar_todo()
            self.board.juego_terminado = True
            self._actualizar_tablero()
            self._mostrar_derrota()
            return
        self.timer_id = self.ventana.after(1000, self._tick_timer)

    def _detener_timer(self):
        if self.timer_id:
            self.ventana.after_cancel(self.timer_id)
            self.timer_id = None

    def _mostrar_victoria(self):
        self._ventana_resultado("victory", COLOR_BG_VICTORY)

    def _mostrar_derrota(self):
        self._ventana_resultado("defeat", COLOR_BG_DEFEAT)

    def _ventana_resultado(self, tipo, bg_color):
        result = tk.Toplevel(self.ventana)
        result.title("Resultado")
        result.configure(bg=bg_color)
        result.resizable(False, False)

        if tipo == "victory":
            banner_img = self.assets.banner_victoria()
        else:
            banner_img = self.assets.banner_derrota()

        frame_int = tk.Frame(result, bg=bg_color)
        frame_int.pack(expand=True, padx=40, pady=25)

        lbl_banner = tk.Label(frame_int, image=banner_img, bg=bg_color)
        lbl_banner.image = banner_img
        lbl_banner.pack(pady=(0, 15))

        btn_reintentar_img = self.assets.btn_reintentar()
        btn1 = tk.Label(frame_int, image=btn_reintentar_img, bg=bg_color, cursor="hand2")
        btn1.image = btn_reintentar_img
        btn1.pack(pady=4)
        btn1.bind("<Button-1>", lambda e: self._reintentar(result))

        btn_volver_img = self.assets.btn_volver()
        btn2 = tk.Label(frame_int, image=btn_volver_img, bg=bg_color, cursor="hand2")
        btn2.image = btn_volver_img
        btn2.pack(pady=4)
        btn2.bind("<Button-1>", lambda e: self._volver_menu(result))

        btn_salir_img = self.assets.btn_salir()
        btn3 = tk.Label(frame_int, image=btn_salir_img, bg=bg_color, cursor="hand2")
        btn3.image = btn_salir_img
        btn3.pack(pady=4)
        btn3.bind("<Button-1>", lambda e: self._salir_juego(result))

        result.update_idletasks()
        x = (result.winfo_screenwidth() // 2) - (result.winfo_reqwidth() // 2)
        y = (result.winfo_screenheight() // 2) - (result.winfo_reqheight() // 2)
        result.geometry(f"+{x}+{y}")

    def _reintentar(self, ventana_resultado):
        ventana_resultado.destroy()
        self.board.reiniciar()
        self.tiempo_restante = self.board.tiempo_limite
        self.cell_size = self._calcular_cell_size()
        self._mostrar_juego()

    def _salir_juego(self, ventana_resultado):
        ventana_resultado.destroy()
        self.ventana.destroy()

    def _volver_menu(self, ventana_resultado):
        ventana_resultado.destroy()
        self._mostrar_menu()

    def ejecutar(self):
        self.ventana.mainloop()

if __name__ == "__main__":
    juego = BuscaminasApp()
    juego.ejecutar()
