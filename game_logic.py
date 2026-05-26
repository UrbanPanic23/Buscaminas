import random

class Board:
    CUBIERTA = 0
    DESCUBIERTA = 1

    VACIA = 0
    MINA = -1
    BANDERA = -2

    DIFICULTADES = {
        "nivel1": {"filas": 6, "columnas": 6, "minas": 7, "tiempo": 120},
        "nivel2": {"filas": 12, "columnas": 12, "minas": 28, "tiempo": 300},
        "nivel3": {"filas": 18, "columnas": 18, "minas": 64, "tiempo": 600},
    }

    def __init__(self, dificultad="principiante"):
        cfg = self.DIFICULTADES[dificultad]
        self.filas = cfg["filas"]
        self.columnas = cfg["columnas"]
        self.total_minas = cfg["minas"]
        self.tiempo_limite = cfg["tiempo"]
        self.total_celdas = self.filas * self.columnas
        self.juego_terminado = False
        self.victoria = False
        self.banderas_colocadas = 0
        self.iniciado = False
        self._inicializar()

    def _inicializar(self):
        self.tipo = [[self.VACIA] * self.columnas for _ in range(self.filas)]
        self.estado = [[self.CUBIERTA] * self.columnas for _ in range(self.filas)]
        self.bandera = [[False] * self.columnas for _ in range(self.filas)]

    def colocar_minas(self, fila_evitar=None, col_evitar=None):
        puestos = 0
        while puestos < self.total_minas:
            f = random.randint(0, self.filas - 1)
            c = random.randint(0, self.columnas - 1)
            if self.tipo[f][c] == self.MINA:
                continue
            if f == fila_evitar and c == col_evitar:
                continue
            self.tipo[f][c] = self.MINA
            puestos += 1
        self._calcular_numeros()
        self.iniciado = True

    def _calcular_numeros(self):
        for f in range(self.filas):
            for c in range(self.columnas):
                if self.tipo[f][c] == self.MINA:
                    continue
                self.tipo[f][c] = self._minas_adyacentes(f, c)

    def _minas_adyacentes(self, fila, col):
        count = 0
        for df in [-1, 0, 1]:
            for dc in [-1, 0, 1]:
                if df == 0 and dc == 0:
                    continue
                nf, nc = fila + df, col + dc
                if 0 <= nf < self.filas and 0 <= nc < self.columnas:
                    if self.tipo[nf][nc] == self.MINA:
                        count += 1
        return count

    def toggle_bandera(self, fila, col):
        if self.juego_terminado:
            return
        if self.estado[fila][col] == self.DESCUBIERTA:
            return
        self.bandera[fila][col] = not self.bandera[fila][col]
        if self.bandera[fila][col]:
            self.banderas_colocadas += 1
        else:
            self.banderas_colocadas -= 1

    def destapar(self, fila, col):
        if self.juego_terminado:
            return None
        if self.estado[fila][col] == self.DESCUBIERTA:
            return None
        if self.bandera[fila][col]:
            return None

        if self.tipo[fila][col] == self.MINA:
            self._revelar_todo()
            self.juego_terminado = True
            self.victoria = False
            return "perdiste"

        self._expandir(fila, col)

        if self._es_victoria():
            self.juego_terminado = True
            self.victoria = True
            return "ganaste"
        return None

    def _expandir(self, fila, col):
        if not (0 <= fila < self.filas and 0 <= col < self.columnas):
            return
        if self.estado[fila][col] == self.DESCUBIERTA:
            return
        if self.tipo[fila][col] == self.MINA:
            return

        self.estado[fila][col] = self.DESCUBIERTA

        if self.tipo[fila][col] == self.VACIA:
            for df in [-1, 0, 1]:
                for dc in [-1, 0, 1]:
                    if df == 0 and dc == 0:
                        continue
                    self._expandir(fila + df, col + dc)

    def minas_restantes(self):
        return self.total_minas - self.banderas_colocadas

    def _revelar_todo(self):
        for f in range(self.filas):
            for c in range(self.columnas):
                self.estado[f][c] = self.DESCUBIERTA

    def _es_victoria(self):
        for f in range(self.filas):
            for c in range(self.columnas):
                if self.tipo[f][c] != self.MINA and self.estado[f][c] == self.CUBIERTA:
                    return False
        return True

    def reiniciar(self, dificultad=None):
        if dificultad:
            cfg = self.DIFICULTADES[dificultad]
            self.filas = cfg["filas"]
            self.columnas = cfg["columnas"]
            self.total_minas = cfg["minas"]
            self.tiempo_limite = cfg["tiempo"]
            self.total_celdas = self.filas * self.columnas
        self._inicializar()
        self.juego_terminado = False
        self.victoria = False
        self.banderas_colocadas = 0
        self.iniciado = False
