# 🚀 MEJORAS Y REFACTORIZACIÓN PROPUESTAS

## 1. FIXES INMEDIATOS (Copiar al App.py)

### Fix #1: Inicializar `ultimo_tiempo` en __init__
```python
# En JuegoWorldCross.__init__(), agregar después de self.tiempo_inicio_sesion:
self.ultimo_tiempo = pygame.time.get_ticks()
```

### Fix #2: Hacer `pantalla` global en el evento VIDEORESIZE
```python
# Cambiar la línea del evento VIDEORESIZE de:
pantalla = pygame.display.set_mode((ANCHO, ALTO), pygame.RESIZABLE)
# A:
global pantalla, ANCHO, ALTO
ANCHO, ALTO = evento.w, evento.h
pantalla = pygame.display.set_mode((ANCHO, ALTO), pygame.RESIZABLE)
```

### Fix #3: Mejorar `dividir_texto()` para palabras muy largas
```python
def dividir_texto(texto, max_caracteres):
    palabras = texto.split()
    lineas = []
    linea_actual = ""
    
    for palabra in palabras:
        # Si la palabra sola es más larga que el máximo, dividirla
        if len(palabra) > max_caracteres:
            if linea_actual:
                lineas.append(linea_actual)
                linea_actual = ""
            # Dividir palabra larga en partes
            for i in range(0, len(palabra), max_caracteres):
                lineas.append(palabra[i:i+max_caracteres])
        elif len(linea_actual + " " + palabra) <= max_caracteres:
            if linea_actual:
                linea_actual += " " + palabra
            else:
                linea_actual = palabra
        else:
            lineas.append(linea_actual)
            linea_actual = palabra
    
    if linea_actual:
        lineas.append(linea_actual)
    
    return lineas
```

### Fix #4: Mejorar manejo de letras duplicadas
```python
# En __init__ agregar:
self.letras_indices = {}  # Mapeo: letra -> [índices donde aparece]

# En inicializar_nivel, después de definir respuesta_actual:
self.letras_indices = {}
for i, letra in enumerate(self.respuesta_actual):
    if letra not in self.letras_indices:
        self.letras_indices[letra] = []
    self.letras_indices[letra].append(i)

# Modificar seleccionar_letra:
def seleccionar_letra(self, letra):
    if letra in self.letras_disponibles and len(self.letras_seleccionadas) < len(self.respuesta_actual):
        self.letras_disponibles.remove(letra)
        self.letras_seleccionadas.append(letra)
        self.actualizar_progreso()
        audio.reproducir("correcto", 4)
        
        if random.random() < 0.3:
            crear_particulas_avanzadas(ANCHO//2, 400, 5, "magia", 50)
        
        return True
    return False

# Modificar actualizar_progreso:
def actualizar_progreso(self):
    self.progreso_actual = ["_"] * len(self.respuesta_actual)
    for i, letra in enumerate(self.letras_seleccionadas):
        if i < len(self.respuesta_actual):
            self.progreso_actual[i] = letra
```

### Fix #5: Inicializar `resultado_ganado` en __init__
```python
# En JuegoWorldCross.__init__(), agregar:
self.resultado_ganado = False
```

---

## 2. REFACTORIZACIÓN ARQUITECTÓNICA

### Propuesta: Crear archivo `game_events.py`
Separar toda la lógica de eventos del main():

```python
# game_events.py
class GameEventHandler:
    def __init__(self, juego, audio):
        self.juego = juego
        self.audio = audio
    
    def handle_menu_click(self, botones, mouse_pos):
        for rect, accion in botones:
            if rect.collidepoint(mouse_pos):
                self._ejecutar_accion_menu(accion)
    
    def handle_game_click(self, botones_letras, boton_borrar, boton_enviar, mouse_pos):
        # Lógica de juego...
        pass
    
    def handle_options_click(self, checkboxes, opciones, mouse_pos):
        # Lógica de opciones...
        pass
    
    def _ejecutar_accion_menu(self, accion):
        if accion == "jugar":
            self.juego.pantalla_actual = "seleccion_mundo"
        elif accion == "logros":
            self.juego.pantalla_actual = "logros"
        # ... etc
        self.audio.reproducir("click", 9)
```

### Propuesta: Crear archivo `game_renderer.py`
Separar toda la lógica de dibujo:

```python
# game_renderer.py
class GameRenderer:
    def __init__(self, pantalla, fuentes, colores):
        self.pantalla = pantalla
        self.fuentes = fuentes
        self.colores = colores
    
    def draw_menu(self, juego):
        # Implementar dibujar_pantalla_menu aquí
        pass
    
    def draw_game(self, juego):
        # Implementar dibujar_pantalla_juego aquí
        pass
    
    # ... etc para todas las pantallas
```

### Propuesta: Crear archivo `game_models.py`
Organizar estructuras de datos:

```python
# game_models.py
from dataclasses import dataclass

@dataclass
class Level:
    id: int
    pregunta: str
    respuesta: str
    pista: str
    pista_extra: str
    dificultad: int
    recompensa_base: int
    tiempo: int
    tipo: str

@dataclass
class World:
    id: int
    nombre: str
    nombre_corto: str
    icono: str
    color: tuple
    niveles: dict[int, Level]
    
    def is_completed(self, niveles_completados: list) -> bool:
        return all(f"{self.id}-{n}" in niveles_completados 
                   for n in self.niveles.keys())

@dataclass
class Achievement:
    id: str
    nombre: str
    descripcion: str
    recompensa: int
    icono: str
    secreto: bool = False
```

---

## 3. MEJORAS DE RENDIMIENTO

### Mejora #1: Cache de fuentes renderizadas
```python
class TextCache:
    def __init__(self):
        self.cache = {}
    
    def get_text(self, texto, fuente, color, key=None):
        k = key or f"{texto}_{color}_{fuente}"
        if k not in self.cache:
            self.cache[k] = fuente.render(texto, True, color)
        return self.cache[k]
    
    def clear(self):
        self.cache.clear()

text_cache = TextCache()
```

### Mejora #2: Pool de partículas
```python
class ParticlePool:
    def __init__(self, max_particles=5000):
        self.pool = [ParticulaAvanzada(0, 0, (0,0,0)) for _ in range(max_particles)]
        self.active = []
        self.inactive = list(self.pool)
    
    def get_particle(self):
        if self.inactive:
            return self.inactive.pop()
        return None
    
    def return_particle(self, particle):
        self.inactive.append(particle)
```

### Mejora #3: Batch rendering de círculos
```python
def dibujar_circulos_batch(pantalla, circulos):
    """Dibuja múltiples círculos de forma eficiente"""
    for x, y, radio, color in circulos:
        pygame.draw.circle(pantalla, color, (x, y), radio)
```

---

## 4. NUEVAS CARACTERÍSTICAS SUGERIDAS

### Feature #1: Sistema de Daily Quest
```python
@dataclass
class DailyQuest:
    id: str
    nombre: str
    descripcion: str
    objetivo: int
    tipo: str  # "niveles_completados", "puntuacion_total", etc
    recompensa: int
    fecha_inicio: datetime

class QuestManager:
    def __init__(self):
        self.quests_activos = []
        self.quests_completados = []
    
    def generar_quests_diarios(self):
        hoy = datetime.date.today()
        # Generar 3 quests aleatorios...
    
    def completar_quest(self, quest_id):
        # Dar recompensa...
        pass
```

### Feature #2: Sistema de Ranking Online
```python
class RankingManager:
    def __init__(self, api_url):
        self.api_url = api_url
    
    def submit_score(self, player_name, score):
        # POST request a servidor...
        pass
    
    def get_top_100(self):
        # GET request al servidor...
        pass
```

### Feature #3: Sistema de Desafíos Multijugador
```python
class MultiplayerChallenge:
    def __init__(self, world_id, level_id, player1, player2):
        self.world_id = world_id
        self.level_id = level_id
        self.player1 = player1
        self.player2 = player2
        self.scores = {player1: 0, player2: 0}
        self.start_time = time.time()
    
    def end_challenge(self):
        duracion = time.time() - self.start_time
        return self.determinar_ganador(duracion)
```

### Feature #4: Sistema de Temas Personalizados
```python
class Theme:
    def __init__(self, nombre, colores_primarios, fuente):
        self.nombre = nombre
        self.colores = colores_primarios
        self.fuente = fuente

class ThemeManager:
    def __init__(self):
        self.themes = {
            "dark": Theme("Dark", {...}, ...),
            "light": Theme("Light", {...}, ...),
            "neon": Theme("Neon", {...}, ...),
        }
        self.tema_actual = "dark"
```

### Feature #5: Sistema de Estadísticas Detalladas
```python
@dataclass
class GameStats:
    total_tiempo_jugado: float
    niveles_completados: int
    niveles_fallidos: int
    racha_máxima: int
    respuestas_correctas: int
    respuestas_incorrectas: int
    power_ups_usados: dict
    dinero_gastado: int
    logros_desbloqueados: int
    
    def get_accuracy(self) -> float:
        total = self.respuestas_correctas + self.respuestas_incorrectas
        return self.respuestas_correctas / total if total > 0 else 0
    
    def get_tiempo_promedio_por_nivel(self) -> float:
        return self.total_tiempo_jugado / self.niveles_completados
```

---

## 5. MEJORAS DE UX/UI

### UI #1: Agregar confirmación de borrado de progreso
### UI #2: Agregar animaciones de transición entre pantallas
### UI #3: Agregar tutorial para nuevos jugadores
### UI #4: Agregar contador de intentos
### UI #5: Agregar previsualizador de respuesta antes de enviar
### UI #6: Agregar indicador de dificultad visual
### UI #7: Agregar animación de ganador con confeti mejorado
### UI #8: Feedback haptico en teléfono (si se porta)
### UI #9: Reemplazar subrayado de letras por casillas vacías (mejora visual de adivinanza)
### UI #10: Centralizar gestión de logos e imágenes en carpeta `assets/` y soportar múltiples resoluciones (HD/SD)
### UI #11: Preparar el juego para internacionalización (i18n) con archivos JSON por idioma

---

## 6. MEJORAS DE GAMEPLAY

### Gameplay #1: Difficulty Balancing
- Ajustar cantidad de letras extra según dificultad
- Ajustar bonus según dificultad
- Mostrar siempre el alfabeto completo en pantalla (no solo las letras necesarias) para aumentar desafío y claridad visual

### Gameplay #2: Progresive Difficulty
- Aumentar gradualmente la dificultad
- Introducir nuevos poder-ups gradualmente

### Gameplay #3: Penalty System
- Penalizar respuestas incorrectas frecuentes
- Bonus por racha larga

### Gameplay #4: Combo System
- Racha >= 5: +10% recompensa
- Racha >= 10: +25% recompensa
- Racha >= 20: +50% recompensa

---

## 7. MEJORAS DE CONTENIDO

### Contenido #1: Agregar más mundos
- Mundo 6: Historia Medieval
- Mundo 7: Literatura Clásica
- Mundo 8: Geografía Extrema

### Contenido #2: Mini-games
- Memory matching
- Timed challenges
- Pattern recognition

### Contenido #3: Seasonal Events
- Navidad (diciembre)
- Día de muertos (octubre)
- Carnaval (febrero)

---

## Tiempo Estimado de Implementación
- Fixes críticos: 15 minutos
- Refactorización: 3-4 horas
- Nuevas features: 10-15 horas
- Mejoras de contenido: 5-10 horas

