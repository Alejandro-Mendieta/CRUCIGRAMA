# 🛠️ GUÍA DE DESARROLLO Y EXTENSIÓN

## SECCIÓN 1: CÓMO AGREGAR NUEVOS CONTENIDOS

### 1.1 Agregar un Nuevo Mundo

**Paso 1:** Abre `App.py` y encuentra el diccionario `mundos` (alrededor de línea 388)

**Paso 2:** Agrega una entrada nueva:

```python
mundos = {
    1: { ... },  # Mundos existentes
    
    # NUEVO MUNDO - MUNDO 6
    6: {
        "id": 6,
        "nombre": "📚 MUNDO 6: LITERATURA UNIVERSAL",
        "nombre_corto": "LITERATURA",
        "color": COLORS["morado_claro"],
        "color_secundario": (150, 100, 200),
        "color_terciario": COLORS["dorado"],
        "icono": "📚",
        "descripcion": "Las historias que marcaron la humanidad",
        "historia": "Grandes autores en un viaje a través del tiempo...",
        "jefe_final": "EL QUIJOTE",
        "jefe_final_nombre": "MIGUEL DE CERVANTES",
        "requisito_mundo": 5,  # Requiere completar mundo 5
        "niveles": {
            1: {
                "pregunta": "Autor de '1984'",
                "respuesta": "ORWELL",
                "pista": "George ___",
                "pista_extra": "Distopía totalitaria",
                "dificultad": 3,
                "recompensa_base": 250,
                "tiempo": 75,
                "tipo": "normal"
            },
            2: {
                "pregunta": "Autora de 'Jane Eyre'",
                "respuesta": "BRONTE",
                "pista": "Charlotte ___",
                "pista_extra": "Novela gótica inglesa",
                "dificultad": 3,
                "recompensa_base": 250,
                "tiempo": 75,
                "tipo": "normal"
            },
            3: {
                "pregunta": "Obra maestra de García Márquez",
                "respuesta": "CIENANOS",
                "pista": "___ años de soledad",
                "pista_extra": "Realismo mágico latinoamericano",
                "dificultad": 4,
                "recompensa_base": 400,
                "tiempo": 60,
                "tipo": "jefe"
            }
        }
    }
}
```

**Paso 3:** Actualizar `nivel_disponible()` en la clase si tiene requisitos especiales

### 1.2 Agregar un Nuevo Nivel a un Mundo Existente

```python
# En el diccionario de mundos, dentro del mundo que quieras:
"niveles": {
    # Niveles existentes...
    4: {
        "pregunta": "Tu pregunta aquí",
        "respuesta": "RESPUESTA",
        "pista": "Pista útil",
        "pista_extra": "Pista adicional",
        "dificultad": 2,  # 1-5
        "recompensa_base": 200,
        "tiempo": 90,
        "tipo": "normal"  # o "jefe"
    }
}
```

### 1.3 Agregar un Nuevo Logro

```python
# En el diccionario `logros` (línea ~598):
"nuevo_logro": {
    "nombre": "🎖️ NOMBRE DEL LOGRO",
    "descripcion": "Descripción de qué se logra",
    "recompensa": 500,  # Monedas ganadas
    "icono": "🎖️",
    "dificultad": "media",  # fácil/media/difícil/épica/legendaria/secreto
    "secreto": False,  # True si no quieres revelar descripción
    "condicion": lambda j: j.monedas >= 5000  # Solo para secretos
}

# Luego, en `verificar_logros()`, agrega la verificación:
if "nuevo_logro" not in self.logros_completados and [tu_condicion]:
    self.completar_logro("nuevo_logro")
```

### 1.4 Agregar una Noticia al Panel

Las noticias están hardcodeadas en `dibujar_pantalla_menu()` línea 1162.

**Cambiar a sistema dinámico sería Mejora #1:**

```python
class NoticiaManager:
    def __init__(self):
        self.noticias = [
            "🎉 NUEVO MUNDO SECRETO",
            "⚡ EVENTO ESPECIAL: 2x MONEDAS",
            # ... más noticias
        ]
    
    def obtener_noticias(self, cantidad=5):
        return self.noticias[-cantidad:]
    
    def agregar_noticia(self, texto):
        self.noticias.append(texto)
```

---

## SECCIÓN 2: CÓMO MODIFICAR MECÁNICAS

### 2.1 Cambiar Fórmula de Recompensa

**Ubicación:** `JuegoWorldCross.verificar_respuesta()` línea ~879

**Actual:**
```python
bonus_tiempo = max(0, self.tiempo_restante) * 2
bonus_racha = self.racha_actual * 10
bonus_perfecto = 100 if len(self.letras_seleccionadas) == len(self.respuesta_actual) else 0
recompensa_total = self.puntuacion_nivel + bonus_tiempo + bonus_racha + bonus_perfecto
```

**Cambiar a:**
```python
# Ejemplo: Bonus mayor por racha
bonus_tiempo = max(0, self.tiempo_restante) * 2
bonus_racha = min(50, self.racha_actual) * 20  # Máximo 50 de racha = 1000 bonus
bonus_dificultad = self.dificultad_nivel * 100
bonus_perfecto = 150 if len(self.letras_seleccionadas) == len(self.respuesta_actual) else 0
recompensa_total = self.puntuacion_nivel + bonus_tiempo + bonus_racha + bonus_dificultad + bonus_perfecto
```

### 2.2 Cambiar Duración del Tiempo por Dificultad

**Ubicación:** `inicializar_nivel()` línea ~863

**Actual:**
```python
self.tiempo_restante = nivel_data.get("tiempo", 90)
```

**Cambiar a:**
```python
# Tiempo base ajustado por dificultad
tiempo_base = nivel_data.get("tiempo", 90)
self.tiempo_restante = tiempo_base - (self.dificultad_nivel * 5)  # -5s por cada nivel de dificultad
```

### 2.3 Cambiar Cantidad de Vidas

**Ubicación:** `__init__()` línea ~778

**Actual:**
```python
self.vidas = 3
```

**Cambiar a:**
```python
# Vidas escalables con nivel del jugador
self.vidas = 2 + (self.nivel_jugador // 10)  # +1 vida cada 10 niveles
```

### 2.4 Cambiar Cantidad de Letras Extra

**Ubicación:** `inicializar_nivel()` línea ~868-870

**Actual:**
```python
letras_extra_count = max(8, 12 - len(self.respuesta_actual) + self.dificultad_nivel * 2)
```

**Cambiar a:**
```python
# Más letras en dificultades altas
base_letras = 10
letras_por_dificultad = self.dificultad_nivel * 3
respuesta_length = len(self.respuesta_actual)
letras_extra_count = max(base_letras, base_letras + letras_por_dificultad - respuesta_length)
```

---

## SECCIÓN 3: CÓMO AGREGAR NUEVOS POWER-UPS

### 3.1 Agregar un Nuevo Power-up

**Paso 1:** Agregar al diccionario inicial en `__init__()`:

```python
self.power_ups = {
    "pista": 3,
    "tiempo": 2,
    "letra": 2,
    "saltear": 1,
    # Nuevo:
    "reversa": 0  # Ver todas las letras por 5 segundos
}
```

**Paso 2:** Implementar lógica en `usar_powerup()`:

```python
def usar_powerup(self, tipo):
    if self.power_ups.get(tipo, 0) <= 0:
        return False
    
    self.power_ups[tipo] -= 1
    audio.reproducir("powerup", 6)
    
    if tipo == "pista":
        # ... código existente
        pass
    elif tipo == "tiempo":
        # ... código existente
        pass
    elif tipo == "letra":
        # ... código existente
        pass
    elif tipo == "saltear":
        # ... código existente
        pass
    elif tipo == "reversa":
        # NUEVO: Mostrar todas las letras correctas por 5 segundos
        self.efecto_especial = {
            "tipo": "reversa",
            "duracion": 5,
            "letras_reveladas": list(self.respuesta_actual)
        }
        self.mostrar_notificacion("✨ ¡VISIÓN REVELADA!", COLORS["morado"], 150)
    
    return True
```

**Paso 3:** Agregar al sistema de tienda:

```python
# En dibujar_pantalla_tienda(), agregar a articulos:
articulos = [
    # ... artículos existentes
    ("✨ VISIÓN REVELADA", "reversa", 750, COLORS["morado"], "Ve todas las letras 5s"),
]
```

### 3.2 Implementar Efecto Visual del Power-up

En la pantalla de juego, modificar dibujo de letras:

```python
# En dibujar_pantalla_juego():
if juego.efecto_especial and juego.efecto_especial["tipo"] == "reversa":
    # Mostrar todas las letras correctas en oro
    for letra in juego.efecto_especial["letras_reveladas"]:
        # ... código de dibujo con color especial
        pygame.draw.circle(pantalla, COLORS["dorado"], (x, y), 35, 5)
```

---

## SECCIÓN 4: CÓMO AGREGAR SONIDOS

### 4.1 Agregar Nuevo Archivo de Audio

**Paso 1:** Coloca tu archivo `.wav` en `assets/Musica/`

**Paso 2:** En `GestorAudioProfesional.cargar_sonidos_premium()`:

```python
efectos = {
    # Efectos existentes...
    "nuevo_sonido": ("nuevo_sonido.wav", 0.7, "normal"),  # Volumen y tipo
}
```

**Paso 3:** Usar en el código:

```python
audio.reproducir("nuevo_sonido", 0)  # 0 es el número del canal
```

### 4.2 Agregar Música de Fondo para un Mundo

En `inicializar_nivel()`:

```python
# Cambiar música según el mundo
audio.reproducir_musica(f"Musica-Mundo-{self.mundo_actual}.wav")
```

---

## SECCIÓN 5: CÓMO CAMBIAR COLORES Y TEMAS

### 5.1 Agregar Nuevo Color

**Ubicación:** Diccionario `COLORS` línea ~85

```python
COLORS = {
    # Colores existentes...
    "turquesa": (64, 224, 208),
    "salmon": (250, 128, 114),
    "lima": (50, 205, 50),
}
```

### 5.2 Cambiar Esquema de Color de un Mundo

**Ubicación:** Definición del mundo

```python
# De:
"color": COLORS["verde"],
"color_secundario": COLORS["verde_neon"],
"color_terciario": COLORS["verde_oscuro"],

# A:
"color": (0, 180, 150),  # Color turquesa personalizado
"color_secundario": (100, 220, 200),
"color_terciario": (0, 120, 100),
```

### 5.3 Crear un Tema Completamente Nuevo

```python
class TemaOscuro:
    FONDO = (10, 10, 15)
    PRIMARIO = (50, 50, 80)
    SECUNDARIO = (100, 100, 150)
    ACENTO = (200, 200, 255)
    TEXTO_PRINCIPAL = (255, 255, 255)
    TEXTO_SECUNDARIO = (150, 150, 200)

class TemaNeon:
    FONDO = (0, 0, 0)
    PRIMARIO = (0, 255, 255)
    SECUNDARIO = (255, 0, 255)
    ACENTO = (0, 255, 0)
    TEXTO_PRINCIPAL = (0, 255, 255)
    TEXTO_SECUNDARIO = (255, 0, 255)
```

---

## SECCIÓN 6: DEBUGGING Y TESTING

### 6.1 Modo Debug

```python
# Agregar al inicio de main():
DEBUG = True

if DEBUG:
    print("=== MODO DEBUG ACTIVADO ===")
    juego.monedas = 10000  # Infinitas monedas para probar
    juego.mundo_actual = 5  # Saltarse a último mundo
    juego.nivel_jugador = 50  # Máximo nivel
    juego.power_ups = {
        "pista": 99,
        "tiempo": 99,
        "letra": 99,
        "saltear": 99
    }
```

### 6.2 Logging

```python
import logging

logging.basicConfig(
    filename='worldcross.log',
    level=logging.DEBUG,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

# Usar en código:
logging.info(f"Jugador completó nivel {juego.nivel_actual} del mundo {juego.mundo_actual}")
logging.debug(f"Respuesta ingresada: {respuesta}, correcta: {juego.respuesta_actual}")
logging.error(f"Error cargando archivo de audio: {e}")
```

### 6.3 Test Unitario Ejemplo

```python
import unittest

class TestJuegoWorldCross(unittest.TestCase):
    
    def setUp(self):
        self.juego = JuegoWorldCross()
    
    def test_inicializar_nivel(self):
        self.juego.inicializar_nivel(1, 1)
        self.assertEqual(self.juego.respuesta_actual, "PYTHON")
        # ahora debe mostrar las 26 letras del alfabeto
        self.assertEqual(len(self.juego.letras_disponibles), 26)
        # progreso_actual se renderiza con casillas vacías, no subrayado
        self.assertNotIn("_", self.juego.progreso_actual)
    
    def test_seleccionar_letra(self):
        self.juego.inicializar_nivel(1, 1)
        inicial = len(self.juego.letras_disponibles)
        self.juego.seleccionar_letra("P")
        self.assertEqual(len(self.juego.letras_disponibles), inicial - 1)
    
    def test_powerup_letra(self):
        self.juego.inicializar_nivel(1, 1)
        self.juego.power_ups["letra"] = 1
        # antes no hay letras seleccionadas
        self.assertEqual(len(self.juego.letras_seleccionadas), 0)
        self.juego.usar_powerup("letra")
        # se deben haber seleccionado hasta 2 letras correctas
        self.assertTrue(1 <= len(self.juego.letras_seleccionadas) <= 2)
    
    def test_respuesta_correcta(self):
        self.juego.inicializar_nivel(1, 1)
        self.juego.letras_seleccionadas = list("PYTHON")
        resultado = self.juego.verificar_respuesta()
        self.assertTrue(resultado)
    
    def test_respuesta_incorrecta(self):
        self.juego.inicializar_nivel(1, 1)
        self.juego.letras_seleccionadas = list("JAVA!!")
        resultado = self.juego.verificar_respuesta()
        self.assertFalse(resultado)

if __name__ == '__main__':
    unittest.main()
```

---

## SECCIÓN 7: DISTRIBUCIÓN Y EMPAQUETAMIENTO

### 7.1 Crear Ejecutable Standalone

```bash
# Instalar PyInstaller
pip install pyinstaller

# Crear ejecutable
pyinstaller --onefile --windowed --icon=icon.ico --add-data="assets:assets" App.py
```

### 7.2 Crear Instalador (Windows)

```bash
# Instalar NSIS
pip install pyinstaller nsis

# Crear script NSIS
# [crear archivo worldcross.nsi]

# Compilar
makensis worldcross.nsi
```

### 7.3 Crear Versión para Web (Pygame-Web)

```bash
# Usar pgzero o similar
pip install pgzero

# Adaptar código para web
```

---

## SECCIÓN 8: CICLO DE DESARROLLO RECOMENDADO

### Semana 1-2: Fixes
- [ ] Fijar bug de `ultimo_tiempo`
- [ ] Fijar bug de variable global `pantalla`
- [ ] Agregar logging
- [ ] Crear pruebas unitarias

### Semana 3-4: Refactorización
- [ ] Separar `game_events.py`
- [ ] Separar `game_renderer.py`
- [ ] Separar `game_models.py`
- [ ] Mejorar documentación

### Semana 5-6: Nuevas Features
- [ ] Daily Quests
- [ ] Sistema de Ranking
- [ ] Temas personalizados

### Semana 7-8: Contenido
- [ ] Nuevos mundos
- [ ] Nuevos logros
- [ ] Eventos estacionales

### Semana 9-10: Optimización
- [ ] Profile de rendimiento
- [ ] Optimizar partículas
- [ ] Compilar ejecutable

---

## SECCIÓN 9: CHECKLIST ANTES DE RELEASE

- [ ] Todos los bugs arreglados
- [ ] Todos los assets presentes
- [ ] Sin errores de sintaxis
- [ ] Sin crashes en gameplay
- [ ] Balance de dificultad correcto
- [ ] Todos los sonidos funcionan
- [ ] Guardado de datos funciona
- [ ] Datos se persisten correctamente
- [ ] No hay memory leaks
- [ ] Rendimiento > 50 FPS en máquinas bajas
- [ ] Documentación completa
- [ ] Créditos incluidos
- [ ] Licencia definida

