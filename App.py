import random 
import pygame 
from pygame import mixer
import time
import math
import os 
import sys
import json
from datetime import datetime
import hashlib
import base64

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

# =============================================================================
# CONFIGURACIÓN AVANZADA
# =============================================================================
pygame.init()
pygame.mixer.pre_init(frequency=44100, size=-16, channels=32, buffer=2048)
pygame.mixer.init()

# Configuración de pantalla ultra HD
INFO_PANTALLA = pygame.display.Info()
ANCHO_BASE, ALTO_BASE = 1600, 900
ANCHO, ALTO = ANCHO_BASE, ALTO_BASE
pantalla = pygame.display.set_mode((ANCHO, ALTO), pygame.RESIZABLE | pygame.DOUBLEBUF)
pygame.display.set_caption("🌍 WORLD CROSS: EL LEGADO DE LAS PALABRAS - EDICIÓN DELUXE")

# =============================================================================
# SISTEMA DE CONFIGURACIÓN AVANZADA
# =============================================================================
class Configuracion:
    def __init__(self):
        self.archivo = "config_worldcross.json"
        self.datos = self.cargar()
        
    def cargar(self):
        try:
            with open(self.archivo, "r") as f:
                return json.load(f)
        except:
            return {
                "volumen_musica": 0.7,
                "volumen_efectos": 0.8,
                "musica_activada": True,
                "efectos_activados": True,
                "pantalla_completa": False,
                "calidad_grafica": "alta",
                "idioma": "es",
                "controles": "mouse",
                "dificultad_predeterminada": "normal",
                "notificaciones": True,
                "animaciones": True,
                "antialiasing": True,
                "vsync": True,
                "fps_limite": 60
            }
    
    def guardar(self):
        try:
            with open(self.archivo, "w") as f:
                json.dump(self.datos, f, indent=4)
        except:
            pass

config = Configuracion()

# =============================================================================
# COLORES PROFESIONALES CON GRADIENTES COMPLEJOS
# =============================================================================
COLORS = {
    "fondo_oscuro": (5, 10, 20),
    "fondo_medio": (15, 25, 40),
    "fondo_claro": (25, 40, 60),
    "azul": (74, 144, 226),
    "azul_oscuro": (44, 114, 196),
    "azul_claro": (104, 174, 255),
    "azul_neon": (0, 255, 255),
    "morado": (156, 39, 176),
    "morado_oscuro": (106, 0, 126),
    "morado_claro": (186, 69, 236),
    "verde": (76, 209, 55),
    "verde_oscuro": (46, 179, 25),
    "verde_neon": (0, 255, 128),
    "rojo": (235, 77, 75),
    "rojo_oscuro": (185, 27, 25),
    "rojo_neon": (255, 0, 128),
    "naranja": (245, 166, 35),
    "naranja_oscuro": (195, 116, 0),
    "dorado": (255, 215, 0),
    "dorado_oscuro": (205, 165, 0),
    "plata": (192, 192, 192),
    "bronce": (205, 127, 50),
    "blanco": (255, 255, 255),
    "blanco_rotura": (240, 240, 245),
    "negro": (0, 0, 0),
    "gris": (128, 128, 128),
    "gris_claro": (200, 200, 200),
    "gris_oscuro": (64, 64, 64),
    "amarillo": (255, 255, 0)
}

# =============================================================================
# FUENTES PREMIUM (CORREGIDO)
# =============================================================================
class Fuentes:
    def __init__(self):
        self.cargadas = {}
        self.cargar_todas()
    
    def cargar_todas(self):
        # Añadir más tamaños para evitar KeyError
        tamanos = [24, 30, 36, 48, 60, 72, 96, 120, 144, 160, 180, 200]
        try:
            for tam in tamanos:
                self.cargadas[tam] = pygame.font.Font(
                    resource_path('assets/Style/Montserrat-SemiBold.ttf'), tam)
                self.cargadas[f"{tam}_light"] = pygame.font.Font(
                    resource_path('assets/Style/Montserrat-Light.ttf'), tam)
                self.cargadas[f"{tam}_bold"] = pygame.font.Font(
                    resource_path('assets/Style/Montserrat-Bold.ttf'), tam)
        except:
            for tam in tamanos:
                self.cargadas[tam] = pygame.font.Font(None, tam)
                self.cargadas[f"{tam}_light"] = pygame.font.Font(None, tam)
                self.cargadas[f"{tam}_bold"] = pygame.font.Font(None, tam)
    
    def obtener(self, tam, estilo="normal"):
        # Redondear al entero más cercano
        tam_int = int(round(tam))
        
        # Buscar el tamaño más cercano si no existe
        key = f"{tam_int}_{estilo}" if estilo != "normal" else tam_int
        
        if key in self.cargadas:
            return self.cargadas[key]
        
        # Si no existe, buscar el tamaño más cercano
        tamanos_disponibles = [k for k in self.cargadas.keys() if isinstance(k, int)]
        if tamanos_disponibles:
            tam_cercano = min(tamanos_disponibles, key=lambda x: abs(x - tam_int))
            key_cercana = f"{tam_cercano}_{estilo}" if estilo != "normal" else tam_cercano
            if key_cercana in self.cargadas:
                return self.cargadas[key_cercana]
        
        # Último recurso
        return self.cargadas.get(36, pygame.font.Font(None, 36))

fuentes = Fuentes()

# =============================================================================
# SISTEMA DE PARTÍCULAS ULTRA AVANZADO
# =============================================================================
class ParticulaAvanzada:
    def __init__(self, x, y, color, tipo="confeti", tamaño=5, duracion=120):
        self.x = x
        self.y = y
        self.color = color
        self.tipo = tipo
        self.tamaño = tamaño
        self.tamaño_original = tamaño
        self.duracion = duracion
        self.duracion_max = duracion
        self.vx = random.uniform(-5, 5)
        self.vy = random.uniform(-12, -4)
        self.ax = random.uniform(-0.2, 0.2)
        self.ay = 0.5  # gravedad
        self.rotacion = random.randint(0, 360)
        self.vel_rotacion = random.uniform(-10, 10)
        self.fase = random.uniform(0, 2 * math.pi)
        self.opacidad = 255
        self.puntos = self.generar_puntos()
        self.efecto_luz = random.choice(["brillo", "fuego", "hielo", "magia"])
        
    def generar_puntos(self):
        if self.tipo == "estrella":
            puntos = []
            for i in range(5):
                angulo = math.radians(72 * i - 90)
                x1 = math.cos(angulo) * self.tamaño
                y1 = math.sin(angulo) * self.tamaño
                puntos.append((x1, y1))
                
                angulo2 = math.radians(72 * i - 90 + 36)
                x2 = math.cos(angulo2) * (self.tamaño * 0.4)
                y2 = math.sin(angulo2) * (self.tamaño * 0.4)
                puntos.append((x2, y2))
            return puntos
        elif self.tipo == "corazon":
            puntos = []
            for t in range(0, 360, 10):
                rad = math.radians(t)
                x = 16 * math.sin(rad)**3
                y = -(13 * math.cos(rad) - 5 * math.cos(2*rad) - 2 * math.cos(3*rad) - math.cos(4*rad))
                puntos.append((x * self.tamaño/20, y * self.tamaño/20))
            return puntos
        return []
    
    def update(self):
        # Movimiento con física
        self.vx += self.ax
        self.vy += self.ay
        self.x += self.vx
        self.y += self.vy
        
        # Rotación
        self.rotacion += self.vel_rotacion
        
        # Efectos de onda
        self.x += math.sin(self.fase) * 0.5
        self.fase += 0.1
        
        # Opacidad y tamaño
        self.duracion -= 1
        self.opacidad = int(255 * (self.duracion / self.duracion_max))
        self.tamaño = int(self.tamaño_original * (self.duracion / self.duracion_max))
        
        return self.duracion > 0
    
    def draw(self, pantalla):
        if self.opacidad <= 0:
            return
        
        color_con_opacidad = (*self.color, self.opacidad)
        
        if self.tipo == "confeti":
            surf = pygame.Surface((self.tamaño, self.tamaño), pygame.SRCALPHA)
            surf.fill(color_con_opacidad)
            surf_rotada = pygame.transform.rotate(surf, self.rotacion)
            rect = surf_rotada.get_rect(center=(self.x, self.y))
            pantalla.blit(surf_rotada, rect)
            
            # Efecto de brillo
            if self.efecto_luz == "brillo":
                radio = self.tamaño * 2
                surf_brillo = pygame.Surface((radio*2, radio*2), pygame.SRCALPHA)
                pygame.draw.circle(surf_brillo, (255, 255, 255, 50), (radio, radio), radio)
                pantalla.blit(surf_brillo, (self.x - radio, self.y - radio), special_flags=pygame.BLEND_ADD)
        
        elif self.tipo == "circulo":
            pygame.draw.circle(pantalla, color_con_opacidad, (int(self.x), int(self.y)), self.tamaño)
            
        elif self.tipo == "estrella" and self.puntos:
            puntos_rotados = []
            for px, py in self.puntos:
                rad = math.radians(self.rotacion)
                rx = px * math.cos(rad) - py * math.sin(rad)
                ry = px * math.sin(rad) + py * math.cos(rad)
                puntos_rotados.append((self.x + rx, self.y + ry))
            
            if len(puntos_rotados) >= 3:
                pygame.draw.polygon(pantalla, color_con_opacidad, puntos_rotados)

# =============================================================================
# SISTEMA DE SONIDO PROFESIONAL (CORREGIDO)
# =============================================================================
class GestorAudioProfesional:
    def __init__(self):
        self.sonidos = {}
        # Obtener el número máximo de canales soportados por el sistema
        max_canales = mixer.get_num_channels()
        # Usar máximo 8 canales o los que soporte el sistema
        num_canales = min(8, max_canales)
        self.canales = [mixer.Channel(i) for i in range(num_canales)]
        self.musica_actual = None
        self.volumen_musica = config.datos["volumen_musica"]
        self.volumen_efectos = config.datos["volumen_efectos"]
        self.musica_activada = config.datos["musica_activada"]
        self.efectos_activados = config.datos["efectos_activados"]
        
        # Intentar cargar música de fondo
        try:
            if self.musica_activada:
                mixer.music.load(resource_path('assets/Musica/Musica-De-Fondo.wav'))
                mixer.music.set_volume(self.volumen_musica)
                mixer.music.play(-1)
        except:
            pass
        
        # Cargar sonidos solo si existen
        self.cargar_sonidos_premium()
    
    def cargar_sonidos_premium(self):
        efectos = {
            "correcto": ("correcto.wav", 0.5, "normal"),
            "incorrecto": ("incorrecto.wav", 0.5, "normal"),
            "ganador": ("ganador.wav", 0.9, "especial"),
            "perdedor": ("perdedor.wav", 0.9, "especial"),
            "mundo_completo": ("mundo_completo.wav", 1.0, "especial"),
            "intro": ("intro.wav", 0.7, "especial")
        }
        
        for nombre, (archivo, vol, tipo) in efectos.items():
            try:
                ruta = resource_path(f'assets/Musica/{archivo}')
                if os.path.exists(ruta):
                    sonido = mixer.Sound(ruta)
                    sonido.set_volume(vol * self.volumen_efectos)
                    self.sonidos[nombre] = {"sonido": sonido, "tipo": tipo}
            except Exception as e:
                # Silenciar error si no encuentra el archivo
                pass
    
    def reproducir(self, nombre, canal_especifico=None):
        if not self.efectos_activados:
            return
        
        if nombre in self.sonidos:
            try:
                sonido_data = self.sonidos[nombre]
                # Buscar canal libre
                for canal in self.canales:
                    if not canal.get_busy():
                        canal.play(sonido_data["sonido"])
                        break
            except:
                pass
    
    def reproducir_musica(self, nombre, loop=True):
        if not self.musica_activada:
            return
        
        try:
            mixer.music.load(resource_path(f'assets/Musica/{nombre}'))
            mixer.music.set_volume(self.volumen_musica)
            mixer.music.play(-1 if loop else 0)
            self.musica_actual = nombre
        except:
            pass
    
    def set_volumen_musica(self, volumen):
        self.volumen_musica = volumen
        try:
            mixer.music.set_volume(volumen)
        except:
            pass
        config.datos["volumen_musica"] = volumen
        config.guardar()
    
    def set_volumen_efectos(self, volumen):
        self.volumen_efectos = volumen
        for sonido_data in self.sonidos.values():
            try:
                sonido_data["sonido"].set_volume(volumen * (0.5 if sonido_data["tipo"] == "normal" else 0.9))
            except:
                pass
        config.datos["volumen_efectos"] = volumen
        config.guardar()
    
    def reanudar_musica(self):
        try:
            mixer.music.unpause()
        except:
            pass

audio = GestorAudioProfesional()

# =============================================================================
# SISTEMA DE PARTÍCULAS GLOBAL
# =============================================================================
particulas = []
efectos_activos = []

def crear_particulas_avanzadas(x, y, cantidad=50, tipo="confeti", radio=150, explosion=False):
    colores = {
        "confeti": [COLORS["dorado"], COLORS["rojo"], COLORS["azul"], COLORS["verde"], COLORS["morado"]],
        "error": [COLORS["rojo"], COLORS["rojo_oscuro"], COLORS["rojo_neon"]],
        "exito": [COLORS["verde"], COLORS["verde_neon"], COLORS["dorado"]],
        "magia": [COLORS["morado"], COLORS["azul_neon"], COLORS["morado_claro"]],
        "fuego": [COLORS["rojo"], COLORS["naranja"], COLORS["dorado"]],
        "hielo": [COLORS["azul"], COLORS["azul_claro"], COLORS["blanco"]],
        "oro": [COLORS["dorado"], COLORS["dorado_oscuro"], COLORS["amarillo"]]
    }
    
    colores_seleccion = colores.get(tipo, colores["confeti"])
    
    for _ in range(cantidad):
        if explosion:
            angulo = random.uniform(0, 2 * math.pi)
            distancia = random.uniform(0, radio)
            x_inicial = x + math.cos(angulo) * distancia
            y_inicial = y + math.sin(angulo) * distancia
        else:
            x_inicial = x + random.uniform(-radio, radio)
            y_inicial = y + random.uniform(-radio, radio)
        
        color = random.choice(colores_seleccion)
        tamanio = random.randint(3, 12)
        duracion = random.randint(60, 180)
        
        particula = ParticulaAvanzada(x_inicial, y_inicial, color, tipo, tamanio, duracion)
        
        if explosion:
            particula.vx = math.cos(angulo) * random.uniform(5, 15)
            particula.vy = math.sin(angulo) * random.uniform(5, 15) - 5
        
        particulas.append(particula)

# =============================================================================
# ESTRUCTURA DE MUNDOS ÉPICA
# =============================================================================
mundos = {
    1: {
        "id": 1,
        "nombre": "🌍 MUNDO 1: EL AMANECER DIGITAL",
        "nombre_corto": "AMANECER",
        "color": COLORS["azul"],
        "color_secundario": COLORS["azul_claro"],
        "color_terciario": COLORS["azul_neon"],
        "icono": "🌍",
        "descripcion": "Los orígenes de la tecnología moderna",
        "historia": "En el principio de la era digital, surgieron los primeros lenguajes...",
        "jefe_final": "BÚSQUEDA BINARIA",
        "jefe_final_nombre": "ALAN TURING",
        "requisito_mundo": None,
        "niveles": {
            1: {
                "pregunta": "Lenguaje de programación creado por Guido van Rossum",
                "respuesta": "PYTHON",
                "pista": "🐍 Una serpiente que programa",
                "pista_extra": "Lleva el nombre de un grupo de comedia británico",
                "dificultad": 1,
                "recompensa_base": 100,
                "tiempo": 90,
                "tipo": "normal",
                "logro": "pythonista",
                "imagen": "python.png"
            },
            2: {
                "pregunta": "Sistema operativo de código abierto basado en Linux",
                "respuesta": "UBUNTU",
                "pista": "Filosofía africana: 'humanidad hacia otros'",
                "pista_extra": "Su nombre significa 'soy porque nosotros somos'",
                "dificultad": 1,
                "recompensa_base": 100,
                "tiempo": 90,
                "tipo": "normal"
            },
            3: {
                "pregunta": "Empresa creada por Steve Jobs en un garaje",
                "respuesta": "APPLE",
                "pista": "🍎 La fruta de la tecnología",
                "pista_extra": "Su logo es una manzana mordida",
                "dificultad": 1,
                "recompensa_base": 150,
                "tiempo": 80,
                "tipo": "normal"
            },
            4: {
                "pregunta": "Buscador más famoso de internet",
                "respuesta": "GOOGLE",
                "pista": "Número: 10^100",
                "pista_extra": "Originalmente se llamaba BackRub",
                "dificultad": 1,
                "recompensa_base": 150,
                "tiempo": 80,
                "tipo": "normal"
            },
            5: {
                "pregunta": "Red social fundada por Mark Zuckerberg",
                "respuesta": "FACEBOOK",
                "pista": "Libro de caras digital",
                "pista_extra": "Comenzó en Harvard como Facemash",
                "dificultad": 2,
                "recompensa_base": 200,
                "tiempo": 70,
                "tipo": "jefe"
            }
        }
    },
    2: {
        "id": 2,
        "nombre": "🎨 MUNDO 2: EL RENACIMIENTO ARTÍSTICO",
        "nombre_corto": "RENACIMIENTO",
        "color": COLORS["morado"],
        "color_secundario": COLORS["morado_claro"],
        "color_terciario": (206, 89, 226),
        "icono": "🎨",
        "descripcion": "Grandes obras maestras y sus creadores",
        "historia": "El arte floreció como nunca antes, dejando un legado eterno...",
        "jefe_final": "LA MONA LISA",
        "jefe_final_nombre": "LEONARDO DA VINCI",
        "requisito_mundo": 1,
        "niveles": {
            1: {
                "pregunta": "Pintor de la Mona Lisa",
                "respuesta": "DAVINCI",
                "pista": "Leonardo ___",
                "pista_extra": "También fue inventor y científico",
                "dificultad": 2,
                "recompensa_base": 200,
                "tiempo": 80,
                "tipo": "normal"
            },
            2: {
                "pregunta": "Autor de 'Cien años de soledad'",
                "respuesta": "GARCIA",
                "pista": "Gabriel ___ Márquez",
                "pista_extra": "Premio Nobel de Literatura 1982",
                "dificultad": 2,
                "recompensa_base": 200,
                "tiempo": 80,
                "tipo": "normal"
            },
            3: {
                "pregunta": "Instrumento musical de viento",
                "respuesta": "FLAUTA",
                "pista": "Se sopla para tocar melodías",
                "pista_extra": "Existe desde la prehistoria",
                "dificultad": 2,
                "recompensa_base": 250,
                "tiempo": 70,
                "tipo": "jefe"
            }
        }
    },
    3: {
        "id": 3,
        "nombre": "🔬 MUNDO 3: LA REVOLUCIÓN CIENTÍFICA",
        "nombre_corto": "CIENCIA",
        "color": COLORS["verde"],
        "color_secundario": COLORS["verde_neon"],
        "color_terciario": COLORS["verde_oscuro"],
        "icono": "🔬",
        "descripcion": "Descubrimientos que cambiaron el mundo",
        "historia": "La ciencia nos reveló los secretos del universo...",
        "jefe_final": "TEORÍA DE LA RELATIVIDAD",
        "jefe_final_nombre": "ALBERT EINSTEIN",
        "requisito_mundo": 2,
        "niveles": {
            1: {
                "pregunta": "Partícula subatómica con carga negativa",
                "respuesta": "ELECTRON",
                "pista": "Gira alrededor del núcleo",
                "pista_extra": "Descubierto por J.J. Thomson en 1897",
                "dificultad": 3,
                "recompensa_base": 300,
                "tiempo": 60,
                "tipo": "normal"
            },
            2: {
                "pregunta": "Planeta conocido como 'el planeta rojo'",
                "respuesta": "MARTE",
                "pista": "Dios de la guerra romano",
                "pista_extra": "Tiene dos lunas: Fobos y Deimos",
                "dificultad": 3,
                "recompensa_base": 300,
                "tiempo": 60,
                "tipo": "jefe"
            }
        }
    },
    4: {
        "id": 4,
        "nombre": "⚡ MUNDO 4: EL PODER DE LA ENERGÍA",
        "nombre_corto": "ENERGÍA",
        "color": COLORS["naranja"],
        "color_secundario": (255, 186, 95),
        "color_terciario": (255, 156, 65),
        "icono": "⚡",
        "descripcion": "MUNDO SECRETO - 1000 monedas requeridas",
        "historia": "Leyendas ocultas esperan ser descubiertas...",
        "jefe_final": "CORRIENTE ALTERNA",
        "jefe_final_nombre": "NIKOLA TESLA",
        "requisito_mundo": 3,
        "requiere_monedas": 1000,
        "niveles": {
            1: {
                "pregunta": "Inventor de la corriente alterna",
                "respuesta": "TESLA",
                "pista": "Unidad de medida magnética",
                "pista_extra": "Competía con Edison",
                "dificultad": 4,
                "recompensa_base": 500,
                "tiempo": 50,
                "tipo": "jefe"
            }
        }
    },
    5: {
        "id": 5,
        "nombre": "👽 MUNDO 5: MISTERIOS DEL COSMOS",
        "nombre_corto": "COSMOS",
        "color": COLORS["morado_oscuro"],
        "color_secundario": COLORS["azul_neon"],
        "color_terciario": COLORS["rojo_neon"],
        "icono": "👽",
        "descripcion": "MUNDO ÉPICO - Completa todos los mundos",
        "historia": "Más allá de lo conocido, aguarda lo inexplicable...",
        "jefe_final": "EL GRAN MISTERIO",
        "jefe_final_nombre": "???",
        "requisito_mundo": 4,
        "requiere_todos": True,
        "niveles": {
            1: {
                "pregunta": "Galaxia en la que vivimos",
                "respuesta": "VIALACTEA",
                "pista": "Camino de leche",
                "pista_extra": "En griego significa 'círculo de leche'",
                "dificultad": 5,
                "recompensa_base": 1000,
                "tiempo": 40,
                "tipo": "jefe"
            }
        }
    }
}

# =============================================================================
# SISTEMA DE LOGROS ÉPICOS
# =============================================================================
logros = {
    "primer_paso": {
        "nombre": "🌟 PRIMER PASO",
        "descripcion": "Completa tu primer nivel",
        "recompensa": 100,
        "icono": "👣",
        "dificultad": "fácil",
        "secreto": False
    },
    "coleccionista": {
        "nombre": "📚 COLECCIONISTA",
        "descripcion": "Completa 10 niveles",
        "recompensa": 500,
        "icono": "📚",
        "dificultad": "media",
        "secreto": False
    },
    "maestro": {
        "nombre": "🏆 MAESTRO SUPREMO",
        "descripcion": "Completa todos los niveles",
        "recompensa": 2000,
        "icono": "🏆",
        "dificultad": "épica",
        "secreto": False
    },
    "veloz": {
        "nombre": "⚡ VELOZ",
        "descripcion": "Completa un nivel en menos de 30 segundos",
        "recompensa": 300,
        "icono": "⚡",
        "dificultad": "media",
        "secreto": False
    },
    "perfecto": {
        "nombre": "💯 PERFECTO",
        "descripcion": "Completa un nivel sin errores",
        "recompensa": 400,
        "icono": "💯",
        "dificultad": "difícil",
        "secreto": False
    },
    "racha_10": {
        "nombre": "🔥 RACHA DE 10",
        "descripcion": "10 respuestas correctas seguidas",
        "recompensa": 600,
        "icono": "🔥",
        "dificultad": "difícil",
        "secreto": False
    },
    "explorador": {
        "nombre": "🗺️ EXPLORADOR",
        "descripcion": "Descubre todos los mundos",
        "recompensa": 800,
        "icono": "🗺️",
        "dificultad": "épica",
        "secreto": False
    },
    "millonario": {
        "nombre": "💰 MILLONARIO",
        "descripcion": "Acumula 5000 monedas",
        "recompensa": 1000,
        "icono": "💰",
        "dificultad": "épica",
        "secreto": False
    },
    "leyenda": {
        "nombre": "👑 LEYENDA",
        "descripcion": "Alcanza el nivel 50",
        "recompensa": 1500,
        "icono": "👑",
        "dificultad": "legendaria",
        "secreto": False
    },
    "secreto_1": {
        "nombre": "🔮 MISTERIO ANTIGUO",
        "descripcion": "???",
        "recompensa": 999,
        "icono": "🔮",
        "dificultad": "secreto",
        "secreto": True,
        "condicion": lambda j: j.monedas == 777
    },
    "secreto_2": {
        "nombre": "🎮 GAMER PRO",
        "descripcion": "Juega durante 24 horas acumuladas",
        "recompensa": 2000,
        "icono": "🎮",
        "dificultad": "secreto",
        "secreto": True
    }
}

# =============================================================================
# SISTEMA DE JUEGO PRINCIPAL
# =============================================================================
class JuegoWorldCross:
    def __init__(self):
        self.pantalla_actual = "splash"
        self.mundo_actual = 1
        self.nivel_actual = 1
        self.niveles_completados = []
        self.puntuacion_total = 0
        self.monedas = 500  # Para pruebas, cambiar a 0 en producción
        self.vidas = 3
        self.racha_actual = 0
        self.mejor_racha = 0
        self.nivel_jugador = 1
        self.exp_jugador = 0
        self.exp_requerida = 100
        
        # Variables de nivel actual
        self.respuesta_actual = ""
        self.pista_actual = ""
        self.pista_extra = ""
        self.letras_disponibles = []
        self.letras_seleccionadas = []
        self.progreso_actual = []
        self.tiempo_restante = 90
        self.puntuacion_nivel = 0
        self.dificultad_nivel = 1
        self.tipo_nivel = "normal"
        
        # Power-ups
        self.power_ups = {
            "pista": 3,
            "tiempo": 2,
            "letra": 2,
            "saltear": 1
        }
        
        # Tiempo de juego
        self.tiempo_inicio_sesion = time.time()
        self.tiempo_total_jugado = 0
        self.ultimo_tiempo = pygame.time.get_ticks()  # FIX #1: Inicializar para evitar AttributeError
        
        # Estado de logros
        self.logros_completados = []
        
        # Cargar progreso
        self.cargar_progreso()
        
        # Efectos especiales
        self.temblor = 0
        self.brillo = 0
        self.efecto_especial = None
        self.resultado_ganado = False  # FIX #5: Inicializar resultado_ganado
        
        audio.reproducir_musica("Musica-De-Fondo.wav")
    
    def guardar_progreso(self):
        try:
            datos = {
                "niveles_completados": self.niveles_completados,
                "puntuacion_total": self.puntuacion_total,
                "monedas": self.monedas,
                "mejor_racha": self.mejor_racha,
                "nivel_jugador": self.nivel_jugador,
                "exp_jugador": self.exp_jugador,
                "tiempo_total_jugado": self.tiempo_total_jugado + (time.time() - self.tiempo_inicio_sesion),
                "power_ups": self.power_ups,
                "logros_completados": self.logros_completados
            }
            
            with open("save_worldcross.json", "w") as f:
                json.dump(datos, f, indent=4)
                
            return True
        except:
            return False
    
    def cargar_progreso(self):
        try:
            with open("save_worldcross.json", "r") as f:
                datos = json.load(f)
                self.niveles_completados = datos.get("niveles_completados", [])
                self.puntuacion_total = datos.get("puntuacion_total", 0)
                self.monedas = datos.get("monedas", 0)
                self.mejor_racha = datos.get("mejor_racha", 0)
                self.nivel_jugador = datos.get("nivel_jugador", 1)
                self.exp_jugador = datos.get("exp_jugador", 0)
                self.tiempo_total_jugado = datos.get("tiempo_total_jugado", 0)
                self.power_ups = datos.get("power_ups", {"pista": 3, "tiempo": 2, "letra": 2, "saltear": 1})
                self.logros_completados = datos.get("logros_completados", [])
        except:
            pass
    
    def inicializar_nivel(self, mundo, nivel):
        nivel_data = mundos[mundo]["niveles"][nivel]
        self.respuesta_actual = nivel_data["respuesta"]
        self.pista_actual = nivel_data["pregunta"]
        self.pista_extra = nivel_data.get("pista_extra", "")
        self.puntuacion_nivel = nivel_data["recompensa_base"]
        self.tiempo_restante = nivel_data.get("tiempo", 90)
        self.dificultad_nivel = nivel_data["dificultad"]
        self.tipo_nivel = nivel_data.get("tipo", "normal")
        
        # Mostrar todas las letras del alfabeto (mejora solicitada)
        letras_posibles = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        self.letras_disponibles = list(letras_posibles)
        random.shuffle(self.letras_disponibles)
        # Nota: ahora el usuario verá todas las letras en la pantalla, no solo las posibles
        
        self.letras_seleccionadas = []
        self.progreso_actual = ["_"] * len(self.respuesta_actual)
        
        # Efecto visual
        crear_particulas_avanzadas(ANCHO//2, ALTO//2, 30, "magia")
    
    def verificar_respuesta(self):
        respuesta_usuario = "".join(self.letras_seleccionadas)
        
        if respuesta_usuario == self.respuesta_actual:
            # Cálculo de recompensa
            bonus_tiempo = max(0, self.tiempo_restante) * 2
            bonus_racha = self.racha_actual * 10
            bonus_perfecto = 100 if len(self.letras_seleccionadas) == len(self.respuesta_actual) and self.tipo_nivel == "normal" else 0
            
            recompensa_total = self.puntuacion_nivel + bonus_tiempo + bonus_racha + bonus_perfecto
            
            # Aplicar recompensas
            self.monedas += recompensa_total // 10
            self.puntuacion_total += recompensa_total
            self.exp_jugador += recompensa_total // 5
            self.racha_actual += 1
            self.mejor_racha = max(self.mejor_racha, self.racha_actual)
            
            # Subir de nivel si corresponde
            while self.exp_jugador >= self.exp_requerida:
                self.exp_jugador -= self.exp_requerida
                self.nivel_jugador += 1
                self.exp_requerida = int(self.exp_requerida * 1.5)
                self.mostrar_notificacion(f"🎉 ¡NIVEL {self.nivel_jugador}!", COLORS["dorado"], 180)
                audio.reproducir("logro")
            
            # Marcar nivel completado
            nivel_completado = f"{self.mundo_actual}-{self.nivel_actual}"
            if nivel_completado not in self.niveles_completados:
                self.niveles_completados.append(nivel_completado)
                audio.reproducir("moneda")
            
            # Verificar logros
            self.verificar_logros()
            
            # Efectos visuales
            crear_particulas_avanzadas(ANCHO//2, ALTO//2, 100, "exito", 200, explosion=True)
            audio.reproducir("ganador", 0)
            
            # Mostrar recompensa
            self.mostrar_notificacion(f"💰 +{recompensa_total} PUNTOS", COLORS["dorado"], 120)
            
            # Verificar si es nivel jefe
            if self.tipo_nivel == "jefe":
                self.mostrar_notificacion(f"⚔️ ¡DERROTASTE AL JEFE!", COLORS["rojo_neon"], 240)
                crear_particulas_avanzadas(ANCHO//2, ALTO//2, 200, "fuego", 300)
            
            # Verificar si completó el mundo
            if self.mundo_completado():
                self.mostrar_notificacion(f"🎪 ¡MUNDO {self.mundo_actual} COMPLETADO!", COLORS["dorado"], 300)
                crear_particulas_avanzadas(ANCHO//2, ALTO//2, 300, "confeti", 400)
                audio.reproducir("mundo_completo", 1)
            
            self.guardar_progreso()
            return True
        
        else:
            # Respuesta incorrecta
            self.racha_actual = 0
            self.vidas -= 1
            self.temblor = 15
            
            crear_particulas_avanzadas(ANCHO//2, ALTO//2, 50, "error", 150, explosion=True)
            audio.reproducir("incorrecto", 2)
            
            if self.vidas <= 0:
                self.mostrar_notificacion("💀 GAME OVER", COLORS["rojo"], 300)
                audio.reproducir("perdedor", 3)
                return "game_over"
            
            return False
    
    def mundo_completado(self):
        return all(f"{self.mundo_actual}-{n}" in self.niveles_completados 
                   for n in mundos[self.mundo_actual]["niveles"].keys())
    
    def mundo_disponible(self, mundo_id):
        if mundo_id == 1:
            return True
        
        mundo = mundos[mundo_id]
        
        # Verificar requisito de monedas
        if mundo.get("requiere_monedas", 0) > self.monedas:
            return False
        
        # Verificar requisito de mundo anterior
        if mundo.get("requisito_mundo"):
            mundo_anterior = mundo["requisito_mundo"]
            if not all(f"{mundo_anterior}-{n}" in self.niveles_completados 
                       for n in mundos[mundo_anterior]["niveles"].keys()):
                return False
        
        # Verificar si requiere todos los mundos
        if mundo.get("requiere_todos", False):
            for m_id, m_data in mundos.items():
                if m_id != mundo_id and not all(f"{m_id}-{n}" in self.niveles_completados 
                                               for n in m_data["niveles"].keys()):
                    return False
        
        return True
    
    def nivel_disponible(self, nivel_id):
        if nivel_id == 1:
            return True
        
        nivel_anterior = nivel_id - 1
        return f"{self.mundo_actual}-{nivel_anterior}" in self.niveles_completados
    
    def seleccionar_letra(self, letra):
        if letra in self.letras_disponibles and len(self.letras_seleccionadas) < len(self.respuesta_actual):
            self.letras_disponibles.remove(letra)
            self.letras_seleccionadas.append(letra)
            self.actualizar_progreso()
            audio.reproducir("correcto", 4)
            
            # Pequeño efecto visual
            if random.random() < 0.3:
                crear_particulas_avanzadas(ANCHO//2, 400, 5, "magia", 50)
            
            return True
        return False
    
    def eliminar_ultima_letra(self):
        if self.letras_seleccionadas:
            letra = self.letras_seleccionadas.pop()
            self.letras_disponibles.append(letra)
            random.shuffle(self.letras_disponibles)
            self.actualizar_progreso()
            audio.reproducir("click", 5)
    
    def actualizar_progreso(self):
        for i in range(len(self.respuesta_actual)):
            if i < len(self.letras_seleccionadas):
                self.progreso_actual[i] = self.letras_seleccionadas[i]
            else:
                self.progreso_actual[i] = "_"
    
    def usar_powerup(self, tipo):
        if self.power_ups.get(tipo, 0) <= 0:
            return False
        
        self.power_ups[tipo] -= 1
        audio.reproducir("powerup", 6)
        
        if tipo == "pista":
            # Revelar una letra
            for i, letra in enumerate(self.respuesta_actual):
                if self.progreso_actual[i] == "_":
                    self.seleccionar_letra(letra)
                    break
        
        elif tipo == "tiempo":
            self.tiempo_restante += 30
        
        elif tipo == "letra":
            # Revelar automáticamente hasta dos letras correctas
            # (ahora que todas las letras aparecen, este power-up completa casillas)
            letras_mostrar = random.sample(list(self.respuesta_actual),
                                         min(2, len(self.respuesta_actual)))
            for letra in letras_mostrar:
                if letra not in self.letras_seleccionadas:
                    self.seleccionar_letra(letra)
        
        elif tipo == "saltear":
            # Forzar respuesta correcta
            self.letras_seleccionadas = list(self.respuesta_actual)
            self.actualizar_progreso()
        
        return True
    
    def verificar_logros(self):
        # Primer paso
        if "primer_paso" not in self.logros_completados and len(self.niveles_completados) >= 1:
            self.completar_logro("primer_paso")
        
        # Coleccionista
        if "coleccionista" not in self.logros_completados and len(self.niveles_completados) >= 10:
            self.completar_logro("coleccionista")
        
        # Maestro
        total_niveles = sum(len(m["niveles"]) for m in mundos.values())
        if "maestro" not in self.logros_completados and len(self.niveles_completados) >= total_niveles:
            self.completar_logro("maestro")
        
        # Veloz
        if "veloz" not in self.logros_completados and self.tiempo_restante > 60:
            self.completar_logro("veloz")
        
        # Perfecto
        if "perfecto" not in self.logros_completados and len(self.letras_seleccionadas) == len(self.respuesta_actual):
            self.completar_logro("perfecto")
        
        # Racha 10
        if "racha_10" not in self.logros_completados and self.racha_actual >= 10:
            self.completar_logro("racha_10")
        
        # Explorador
        if "explorador" not in self.logros_completados:
            mundos_disponibles = sum(1 for m_id in mundos.keys() if self.mundo_disponible(m_id))
            if mundos_disponibles >= len(mundos):
                self.completar_logro("explorador")
        
        # Millonario
        if "millonario" not in self.logros_completados and self.monedas >= 5000:
            self.completar_logro("millonario")
        
        # Leyenda
        if "leyenda" not in self.logros_completados and self.nivel_jugador >= 50:
            self.completar_logro("leyenda")
        
        # Secretos
        for logro_id, logro_data in logros.items():
            if logro_data.get("secreto") and logro_id not in self.logros_completados:
                if "condicion" in logro_data and logro_data["condicion"](self):
                    self.completar_logro(logro_id)
    
    def completar_logro(self, logro_id):
        if logro_id in self.logros_completados:
            return
        
        self.logros_completados.append(logro_id)
        recompensa = logros[logro_id]["recompensa"]
        self.monedas += recompensa
        self.mostrar_notificacion(f"🏆 LOGRO: {logros[logro_id]['nombre']} +{recompensa}💰", COLORS["dorado"], 240)
        crear_particulas_avanzadas(ANCHO//2, ALTO//2, 100, "oro", 200)
        audio.reproducir("logro", 7)
    
    def mostrar_notificacion(self, texto, color, duracion):
        efectos_activos.append({
            "tipo": "notificacion",
            "texto": texto,
            "color": color,
            "duracion": duracion,
            "y": 150,
            "alpha": 255
        })
    
    def update(self):
        # Actualizar efectos
        if self.temblor > 0:
            self.temblor -= 1

# =============================================================================
# FUNCIONES DE DIBUJO ULTRA AVANZADAS
# =============================================================================
def dibujar_gradiente_radial(centro, radio, color_inicio, color_fin):
    surf = pygame.Surface((radio*2, radio*2), pygame.SRCALPHA)
    for i in range(radio, 0, -5):
        alpha = int(255 * (i / radio))
        color = (
            int(color_inicio[0] * (i/radio) + color_fin[0] * (1 - i/radio)),
            int(color_inicio[1] * (i/radio) + color_fin[1] * (1 - i/radio)),
            int(color_inicio[2] * (i/radio) + color_fin[2] * (1 - i/radio))
        )
        pygame.draw.circle(surf, color + (alpha,), (radio, radio), i)
    pantalla.blit(surf, (centro[0] - radio, centro[1] - radio))

def dibujar_texto_con_borde(texto, fuente, color_texto, color_borde, x, y, borde=2):
    # Borde
    for dx in [-borde, 0, borde]:
        for dy in [-borde, 0, borde]:
            if dx != 0 or dy != 0:
                texto_borde = fuente.render(texto, True, color_borde)
                pantalla.blit(texto_borde, (x + dx, y + dy))
    
    # Texto principal
    texto_principal = fuente.render(texto, True, color_texto)
    pantalla.blit(texto_principal, (x, y))

def dibujar_texto_3d(texto, fuente, color, x, y, profundidad=3):
    for i in range(profundidad, 0, -1):
        sombra = fuente.render(texto, True, (0, 0, 0))
        pantalla.blit(sombra, (x + i, y + i))
    
    texto_principal = fuente.render(texto, True, color)
    pantalla.blit(texto_principal, (x, y))

def dibujar_boton_ultra(rect, color, texto, hover=False, activo=True):
    if not activo:
        color = COLORS["gris"]
        hover = False
    
    # Sombra
    pygame.draw.rect(pantalla, (0, 0, 0, 100), 
                    (rect.x + 8, rect.y + 8, rect.width, rect.height), border_radius=20)
    
    # Gradiente del botón
    if hover and activo:
        color_superior = tuple(min(c + 40, 255) for c in color)
        color_inferior = color
    else:
        color_superior = color
        color_inferior = tuple(max(c - 40, 0) for c in color)
    
    # Dibujar gradiente
    for i in range(rect.height):
        ratio = i / rect.height
        color_i = tuple(int(color_superior[j] * (1 - ratio) + color_inferior[j] * ratio) 
                       for j in range(3))
        pygame.draw.line(pantalla, color_i, 
                        (rect.x, rect.y + i), 
                        (rect.x + rect.width, rect.y + i))
    
    # Borde brillante
    if hover and activo:
        pygame.draw.rect(pantalla, COLORS["blanco"], rect, 4, border_radius=20)
    else:
        pygame.draw.rect(pantalla, COLORS["blanco"], rect, 2, border_radius=20)
    
    # Texto
    texto_render = fuentes.obtener(36).render(texto, True, COLORS["blanco"])
    texto_rect = texto_render.get_rect(center=rect.center)
    pantalla.blit(texto_render, texto_rect)
    
    # Efecto de brillo al hacer hover
    if hover and activo:
        brillo_surf = pygame.Surface((rect.width, rect.height), pygame.SRCALPHA)
        brillo_surf.fill((255, 255, 255, 30))
        pantalla.blit(brillo_surf, rect)

def dibujar_barra_progreso(x, y, ancho, alto, porcentaje, color, color_fondo=COLORS["gris_oscuro"]):
    # Fondo
    pygame.draw.rect(pantalla, color_fondo, (x, y, ancho, alto), border_radius=alto//2)
    
    # Barra de progreso
    ancho_progreso = int(ancho * min(porcentaje, 1.0))
    if ancho_progreso > 0:
        pygame.draw.rect(pantalla, color, (x, y, ancho_progreso, alto), border_radius=alto//2)
    
    # Borde
    pygame.draw.rect(pantalla, COLORS["blanco"], (x, y, ancho, alto), 2, border_radius=alto//2)

def dibujar_tarjeta_mundo(x, y, ancho, alto, mundo_data, disponible, hover, juego):
    # Sombra
    pygame.draw.rect(pantalla, (0, 0, 0, 100), 
                    (x + 10, y + 10, ancho, alto), border_radius=20)
    
    # Fondo de la tarjeta
    color_fondo = mundo_data["color"] if disponible else COLORS["gris"]
    alpha = 255 if disponible else 128
    
    tarjeta_surf = pygame.Surface((ancho, alto), pygame.SRCALPHA)
    pygame.draw.rect(tarjeta_surf, (*color_fondo, alpha), 
                    tarjeta_surf.get_rect(), border_radius=20)
    pantalla.blit(tarjeta_surf, (x, y))
    
    # Borde
    color_borde = COLORS["blanco"] if hover else mundo_data["color_secundario"]
    pygame.draw.rect(pantalla, color_borde, (x, y, ancho, alto), 4, border_radius=20)
    
    # Icono
    texto_icono = fuentes.obtener(72).render(mundo_data["icono"], True, COLORS["blanco"])
    pantalla.blit(texto_icono, (x + ancho//2 - 36, y + 30))
    
    # Nombre
    nombre_lineas = dividir_texto(mundo_data["nombre_corto"], 15)
    for i, linea in enumerate(nombre_lineas):
        texto_nombre = fuentes.obtener(24).render(linea, True, COLORS["blanco"])
        texto_rect = texto_nombre.get_rect(center=(x + ancho//2, y + 110 + i*25))
        pantalla.blit(texto_nombre, texto_rect)
    
    # Progreso
    completados = sum(1 for n in mundo_data["niveles"].keys() 
                     if f"{mundo_data['id']}-{n}" in juego.niveles_completados)
    total = len(mundo_data["niveles"])
    
    texto_progreso = fuentes.obtener(20).render(f"{completados}/{total}", True, COLORS["blanco"])
    pantalla.blit(texto_progreso, (x + ancho//2 - 20, y + 160))
    
    # Barra de progreso pequeña
    dibujar_barra_progreso(x + 30, y + 190, ancho - 60, 10, completados/total, COLORS["verde"])
    
    # Requisitos si no disponible
    if not disponible:
        if mundo_data.get("requiere_monedas", 0) > juego.monedas:
            texto_req = fuentes.obtener(18).render(f"💰 {mundo_data['requiere_monedas']}", True, COLORS["dorado"])
        else:
            texto_req = fuentes.obtener(18).render("🔒 BLOQUEADO", True, COLORS["rojo"])
        
        texto_rect = texto_req.get_rect(center=(x + ancho//2, y + 220))
        pantalla.blit(texto_req, texto_rect)
    
    return tarjeta_surf

def dibujar_circulo_nivel(x, y, radio, nivel_id, completado, disponible, tipo="normal"):
    # Sombra
    pygame.draw.circle(pantalla, (0, 0, 0, 100), (x + 5, y + 5), radio)
    
    # Círculo principal
    if completado:
        color = COLORS["verde"]
    elif disponible:
        if tipo == "jefe":
            color = COLORS["rojo"]
        else:
            color = COLORS["azul"]
    else:
        color = COLORS["gris"]
    
    # Efecto de brillo
    for i in range(3):
        alpha = 100 - i * 30
        pygame.draw.circle(pantalla, color + (alpha,), (x, y), radio - i*5)
    
    # Círculo sólido
    pygame.draw.circle(pantalla, color, (x, y), radio - 5)
    pygame.draw.circle(pantalla, COLORS["blanco"], (x, y), radio, 3)
    
    # Número
    texto_num = fuentes.obtener(36).render(str(nivel_id), True, COLORS["blanco"])
    texto_rect = texto_num.get_rect(center=(x, y))
    pantalla.blit(texto_num, texto_rect)
    
    # Icono especial para jefes
    if tipo == "jefe" and disponible and not completado:
        texto_jefe = fuentes.obtener(24).render("⚔️", True, COLORS["rojo_neon"])
        pantalla.blit(texto_jefe, (x + 30, y - 40))
    
    # Check de completado
    if completado:
        pygame.draw.circle(pantalla, COLORS["dorado"], (x + 30, y - 30), 15)
        pygame.draw.line(pantalla, COLORS["blanco"], (x + 26, y - 30), (x + 30, y - 26), 3)
        pygame.draw.line(pantalla, COLORS["blanco"], (x + 30, y - 26), (x + 38, y - 34), 3)

# =============================================================================
# FUNCIÓN DIBUJAR_PANTALLA_SPLASH CORREGIDA
# =============================================================================
def dibujar_pantalla_splash(juego):
    pantalla.fill(COLORS["fondo_oscuro"])
    
    # Estrellas animadas
    tiempo = pygame.time.get_ticks() / 1000
    for i in range(100):
        x = (i * 23 + tiempo * 50) % ANCHO
        y = (i * 17) % ALTO
        brillo = 50 + int(math.sin(tiempo * 2 + i) * 30)
        pygame.draw.circle(pantalla, (brillo, brillo, brillo), (int(x), int(y)), 1)
    
    # Logo animado
    escala = 1 + math.sin(tiempo * 2) * 0.05
    texto_principal = "WORLD CROSS"
    
    # Sombras - CORREGIDO: Limitar tamaño máximo
    for i in range(10, 0, -2):
        tam_fuente = min(int(120 * escala) + i, 180)  # Limitar a 180 máximo
        sombra = fuentes.obtener(tam_fuente).render(texto_principal, True, (0, 0, 0))
        rect = sombra.get_rect(center=(ANCHO//2 + i, ALTO//3 + i))
        pantalla.blit(sombra, rect)
    
    # Texto principal con gradiente - CORREGIDO: Limitar tamaño máximo
    tam_fuente = min(int(120 * escala), 160)  # Limitar a 160 máximo
    texto_grande = fuentes.obtener(tam_fuente).render(texto_principal, True, COLORS["dorado"])
    rect_grande = texto_grande.get_rect(center=(ANCHO//2, ALTO//3))
    pantalla.blit(texto_grande, rect_grande)
    
    # Subtítulo
    subtitulo = fuentes.obtener(48).render("EL LEGADO DE LAS PALABRAS", True, COLORS["blanco"])
    rect_sub = subtitulo.get_rect(center=(ANCHO//2, ALTO//3 + 100))
    pantalla.blit(subtitulo, rect_sub)
    
    # Versión
    version = fuentes.obtener(24).render("EDICIÓN DELUXE v2.0", True, COLORS["gris_claro"])
    rect_version = version.get_rect(center=(ANCHO//2, ALTO - 100))
    pantalla.blit(version, rect_version)
    
    # Barra de carga
    progreso = (pygame.time.get_ticks() % 3000) / 3000
    barra_rect = pygame.Rect(ANCHO//2 - 200, ALTO//2 + 100, 400, 20)
    pygame.draw.rect(pantalla, COLORS["gris_oscuro"], barra_rect, border_radius=10)
    
    ancho_carga = int(400 * progreso)
    barra_carga = pygame.Rect(ANCHO//2 - 200, ALTO//2 + 100, ancho_carga, 20)
    pygame.draw.rect(pantalla, COLORS["azul"], barra_carga, border_radius=10)
    
    texto_carga = fuentes.obtener(20).render("CARGANDO MUNDOS...", True, COLORS["blanco"])
    rect_carga = texto_carga.get_rect(center=(ANCHO//2, ALTO//2 + 140))
    pantalla.blit(texto_carga, rect_carga)
    
    # Partículas decorativas
    if random.random() < 0.1:
        crear_particulas_avanzadas(random.randint(0, ANCHO), random.randint(0, ALTO), 
                                  1, "estrella", 0)
    
    if progreso > 0.99:
        return True
    return False

def dibujar_pantalla_menu(juego):
    pantalla.fill(COLORS["fondo_oscuro"])
    
    # Fondo dinámico
    tiempo = pygame.time.get_ticks() / 1000
    for i in range(20):
        x = (i * 100 + tiempo * 30) % (ANCHO + 200) - 100
        y = (i * 70 + math.sin(tiempo + i) * 20) % ALTO
        alpha = 30 + int(math.sin(tiempo + i) * 15)
        pygame.draw.circle(pantalla, (50, 50, 70, alpha), (int(x), int(y)), 2)
    
    # Logo
    dibujar_texto_3d("WORLD CROSS", fuentes.obtener(96), COLORS["dorado"], ANCHO//2 - 300, 50, 5)
    
    # Estadísticas del jugador
    stats_rect = pygame.Rect(50, 200, 300, 150)
    pygame.draw.rect(pantalla, COLORS["fondo_medio"], stats_rect, border_radius=15)
    pygame.draw.rect(pantalla, COLORS["azul"], stats_rect, 3, border_radius=15)
    
    y_stats = 220
    stats = [
        f"👑 NIVEL: {juego.nivel_jugador}",
        f"💰 MONEDAS: {juego.monedas}",
        f"🔥 RACHA: {juego.mejor_racha}",
        f"📊 PROGRESO: {len(juego.niveles_completados)}/{sum(len(m['niveles']) for m in mundos.values())}"
    ]
    
    for stat in stats:
        texto_stat = fuentes.obtener(24).render(stat, True, COLORS["blanco"])
        pantalla.blit(texto_stat, (70, y_stats))
        y_stats += 30
    
    # Barra de experiencia
    dibujar_barra_progreso(70, 360, 260, 15, 
                          juego.exp_jugador / juego.exp_requerida, 
                          COLORS["azul_neon"])
    
    texto_exp = fuentes.obtener(18).render(f"EXP: {juego.exp_jugador}/{juego.exp_requerida}", 
                                           True, COLORS["blanco"])
    pantalla.blit(texto_exp, (70, 380))
    
    # Botones principales
    botones = []
    opciones = [
        ("🌍 JUGAR", COLORS["verde"], "jugar"),
        ("🏆 LOGROS", COLORS["morado"], "logros"),
        ("🛒 TIENDA", COLORS["dorado"], "tienda"),
        ("⚙️ OPCIONES", COLORS["gris"], "opciones"),
        ("🚪 SALIR", COLORS["rojo"], "salir")
    ]
    
    for i, (texto, color, accion) in enumerate(opciones):
        y = 450 + i * 80
        boton_rect = pygame.Rect(100, y, 250, 60)
        hover = boton_rect.collidepoint(pygame.mouse.get_pos())
        
        dibujar_boton_ultra(boton_rect, color, texto, hover)
        botones.append((boton_rect, accion))
    
    # Panel de noticias
    noticias_rect = pygame.Rect(ANCHO - 450, 200, 400, 500)
    pygame.draw.rect(pantalla, COLORS["fondo_medio"], noticias_rect, border_radius=20)
    pygame.draw.rect(pantalla, COLORS["morado"], noticias_rect, 3, border_radius=20)
    
    titulo_noticias = fuentes.obtener(30).render("📰 ÚLTIMAS NOTICIAS", True, COLORS["blanco"])
    pantalla.blit(titulo_noticias, (ANCHO - 430, 220))
    
    noticias = [
        "🎉 NUEVO MUNDO SECRETO",
        "⚡ EVENTO ESPECIAL: 2x MONEDAS",
        "🏆 LOGROS ÉPICOS DISPONIBLES",
        "🎁 REGALO DIARIO: +100 MONEDAS",
        "👑 COMPITE EN EL RANKING"
    ]
    
    y_noticias = 270
    for noticia in noticias:
        texto_noticia = fuentes.obtener(22).render(f"• {noticia}", True, COLORS["gris_claro"])
        pantalla.blit(texto_noticia, (ANCHO - 430, y_noticias))
        y_noticias += 35
    
    # Power-ups disponibles
    y_power = 520
    for power, cantidad in juego.power_ups.items():
        if cantidad > 0:
            texto_power = fuentes.obtener(20).render(f"⚡ {power}: {cantidad}", True, COLORS["dorado"])
            pantalla.blit(texto_power, (ANCHO - 430, y_power))
            y_power += 25
    
    return botones

def dibujar_pantalla_mundos(juego):
    pantalla.fill(COLORS["fondo_oscuro"])
    
    # Título
    dibujar_texto_3d("SELECCIONA UN MUNDO", fuentes.obtener(72), COLORS["blanco"], 
                     ANCHO//2 - 350, 30, 4)
    
    # Botón volver
    boton_volver = pygame.Rect(50, 50, 150, 50)
    hover_volver = boton_volver.collidepoint(pygame.mouse.get_pos())
    dibujar_boton_ultra(boton_volver, COLORS["rojo"], "← VOLVER", hover_volver)
    
    # Grid de mundos
    botones_mundo = []
    x_inicial = 100
    y_inicial = 150
    ancho_tarjeta = 300
    alto_tarjeta = 350
    
    for mundo_id, mundo_data in mundos.items():
        disponible = juego.mundo_disponible(mundo_id)
        
        # Calcular posición
        x = x_inicial + ((mundo_id - 1) % 3) * (ancho_tarjeta + 50)
        y = y_inicial + ((mundo_id - 1) // 3) * (alto_tarjeta + 50)
        
        if y + alto_tarjeta < ALTO - 100:
            rect = pygame.Rect(x, y, ancho_tarjeta, alto_tarjeta)
            hover = rect.collidepoint(pygame.mouse.get_pos())
            
            dibujar_tarjeta_mundo(x, y, ancho_tarjeta, alto_tarjeta, mundo_data, disponible, hover, juego)
            
            botones_mundo.append((mundo_id, rect, disponible))
    
    return botones_mundo, boton_volver

def dibujar_pantalla_niveles(juego):
    pantalla.fill(COLORS["fondo_oscuro"])
    
    mundo_data = mundos[juego.mundo_actual]
    
    # Cabecera con gradiente
    header_rect = pygame.Rect(0, 0, ANCHO, 150)
    for i in range(header_rect.height):
        ratio = i / header_rect.height
        color = tuple(int(mundo_data["color"][j] * (1 - ratio) + mundo_data["color_secundario"][j] * ratio) 
                     for j in range(3))
        pygame.draw.line(pantalla, color, (0, i), (ANCHO, i))
    
    # Título del mundo
    titulo = fuentes.obtener(60).render(mundo_data["nombre"], True, COLORS["blanco"])
    titulo_rect = titulo.get_rect(center=(ANCHO//2, 50))
    pantalla.blit(titulo, titulo_rect)
    
    # Historia
    if mundo_data.get("historia"):
        historia = fuentes.obtener(24).render(f'"{mundo_data["historia"][:60]}..."', True, COLORS["gris_claro"])
        historia_rect = historia.get_rect(center=(ANCHO//2, 100))
        pantalla.blit(historia, historia_rect)
    
    # Botón volver
    boton_volver = pygame.Rect(50, 20, 180, 50)
    hover_volver = boton_volver.collidepoint(pygame.mouse.get_pos())
    dibujar_boton_ultra(boton_volver, COLORS["rojo"], "← MUNDOS", hover_volver)
    
    # Botón de jefe final
    if mundo_data.get("jefe_final"):
        texto_jefe = fuentes.obtener(28).render(f"⚔️ JEFE: {mundo_data['jefe_final_nombre']}", True, COLORS["rojo_neon"])
        pantalla.blit(texto_jefe, (ANCHO - 400, 30))
    
    # Niveles
    botones_nivel = []
    niveles = mundo_data["niveles"]
    
    for i, (nivel_id, nivel_data) in enumerate(niveles.items()):
        fila = i // 5
        columna = i % 5
        x = 150 + columna * 140
        y = 200 + fila * 160
        
        completado = f"{juego.mundo_actual}-{nivel_id}" in juego.niveles_completados
        disponible = juego.nivel_disponible(nivel_id)
        tipo = nivel_data.get("tipo", "normal")
        
        dibujar_circulo_nivel(x, y, 45, nivel_id, completado, disponible, tipo)
        
        # Mostrar recompensa
        texto_recompensa = fuentes.obtener(16).render(f"💰 {nivel_data['recompensa_base']}", True, COLORS["dorado"])
        pantalla.blit(texto_recompensa, (x - 20, y + 50))
        
        botones_nivel.append((nivel_id, x, y, 45, disponible))
    
    return botones_nivel, boton_volver

def dibujar_pantalla_juego(juego):
    pantalla.fill(COLORS["fondo_oscuro"])
    
    # Efecto de temblor
    offset_x = random.randint(-juego.temblor, juego.temblor) if juego.temblor > 0 else 0
    offset_y = random.randint(-juego.temblor, juego.temblor) if juego.temblor > 0 else 0
    
    # Fondo dinámico según tiempo
    tiempo_porcentaje = juego.tiempo_restante / 90
    if juego.tiempo_restante < 10:
        color_fondo = COLORS["rojo_oscuro"]
        if random.random() < 0.1:
            offset_x += random.randint(-5, 5)
            offset_y += random.randint(-5, 5)
    elif juego.tiempo_restante < 30:
        color_fondo = COLORS["naranja_oscuro"]
    else:
        color_fondo = COLORS["fondo_oscuro"]
    
    pantalla.fill(color_fondo)
    
    # Marco decorativo
    marco_rect = pygame.Rect(20 + offset_x, 120 + offset_y, ANCHO - 40, 300)
    pygame.draw.rect(pantalla, COLORS["fondo_medio"], marco_rect, border_radius=30)
    pygame.draw.rect(pantalla, mundos[juego.mundo_actual]["color"], marco_rect, 5, border_radius=30)
    
    # Pregunta
    lineas_pregunta = dividir_texto(juego.pista_actual, 60)
    y_texto = 170 + offset_y
    for linea in lineas_pregunta:
        texto_pregunta = fuentes.obtener(36).render(linea, True, COLORS["blanco"])
        texto_rect = texto_pregunta.get_rect(center=(ANCHO//2 + offset_x, y_texto))
        pantalla.blit(texto_pregunta, texto_rect)
        y_texto += 50
    
    # Pista extra
    if juego.pista_extra:
        texto_pista_extra = fuentes.obtener(24).render(f"💡 {juego.pista_extra}", True, COLORS["gris_claro"])
        pista_rect = texto_pista_extra.get_rect(center=(ANCHO//2 + offset_x, y_texto + 20))
        pantalla.blit(texto_pista_extra, pista_rect)
    
    # Espacio para respuesta
    respuesta_rect = pygame.Rect(ANCHO//2 - 400 + offset_x, 300 + offset_y, 800, 80)
    pygame.draw.rect(pantalla, COLORS["fondo_claro"], respuesta_rect, border_radius=15)
    pygame.draw.rect(pantalla, COLORS["azul"], respuesta_rect, 3, border_radius=15)
    
    # Mostrar progreso (casillas en lugar de subrayado)
    espacio_letras = 60
    inicio_x = ANCHO//2 - (len(juego.progreso_actual) * espacio_letras) // 2 + offset_x
    for i, letra in enumerate(juego.progreso_actual):
        x = inicio_x + i * espacio_letras
        # dibujar contenedor vacío
        caja = pygame.Rect(x - 25, 320 + offset_y, 50, 60)
        pygame.draw.rect(pantalla, COLORS["azul"], caja, 2, border_radius=5)
        if letra != "_":
            texto_letra = fuentes.obtener(48).render(letra, True, COLORS["verde"])
            texto_rect = texto_letra.get_rect(center=(x, 340 + offset_y))
            pantalla.blit(texto_letra, texto_rect)
    
    # Letras disponibles
    y_letras = 450 + offset_y
    letras_por_fila = 12
    botones_letras = []
    
    for i, letra in enumerate(juego.letras_disponibles):
        fila = i // letras_por_fila
        columna = i % letras_por_fila
        x = 200 + columna * 80 + offset_x
        y = y_letras + fila * 90
        
        if y < ALTO - 150:
            # Efecto de brillo
            if random.random() < 0.01:
                dibujar_gradiente_radial((x, y), 40, COLORS["azul"], COLORS["azul_neon"])
            
            # Círculo - diferenciar letras del alfabeto según si aparecen en la respuesta
            if letra in juego.respuesta_actual:
                color_circ = COLORS["azul_oscuro"]
                borde_circ = COLORS["azul"]
            else:
                color_circ = COLORS["gris_oscuro"]
                borde_circ = COLORS["gris"]
            pygame.draw.circle(pantalla, color_circ, (x, y), 35)
            pygame.draw.circle(pantalla, borde_circ, (x, y), 35, 3)
            
            # Letra
            texto_letra = fuentes.obtener(36).render(letra, True, COLORS["blanco"] if letra in juego.respuesta_actual else COLORS["gris_claro"])
            texto_rect = texto_letra.get_rect(center=(x, y))
            pantalla.blit(texto_letra, texto_rect)
            
            botones_letras.append((letra, x, y, 35))
    
    # Botones de control
    boton_borrar = pygame.Rect(ANCHO//2 - 250 + offset_x, ALTO - 100 + offset_y, 200, 50)
    hover_borrar = boton_borrar.collidepoint(pygame.mouse.get_pos())
    dibujar_boton_ultra(boton_borrar, COLORS["rojo"], "BORRAR", hover_borrar)
    
    boton_enviar = pygame.Rect(ANCHO//2 + 50 + offset_x, ALTO - 100 + offset_y, 200, 50)
    hover_enviar = boton_enviar.collidepoint(pygame.mouse.get_pos())
    dibujar_boton_ultra(boton_enviar, COLORS["verde"], "ENVIAR", hover_enviar)
    
    # Power-ups
    y_power = ALTO - 200
    x_power = 50
    for power, cantidad in juego.power_ups.items():
        if cantidad > 0:
            power_rect = pygame.Rect(x_power, y_power, 60, 60)
            hover_power = power_rect.collidepoint(pygame.mouse.get_pos())
            
            pygame.draw.rect(pantalla, COLORS["morado"], power_rect, border_radius=10)
            pygame.draw.rect(pantalla, COLORS["blanco"], power_rect, 2, border_radius=10)
            
            texto_power = fuentes.obtener(20).render(f"{cantidad}", True, COLORS["blanco"])
            pantalla.blit(texto_power, (x_power + 20, y_power + 20))
            
            if hover_power:
                info_power = fuentes.obtener(16).render(power, True, COLORS["blanco"])
                pantalla.blit(info_power, (x_power, y_power - 20))
            
            botones_letras.append((f"power_{power}", x_power + 30, y_power + 30, 30))
            x_power += 80
    
    return botones_letras, boton_borrar, boton_enviar

def dibujar_pantalla_resultado(juego, ganado):
    pantalla.fill(COLORS["fondo_oscuro"])
    
    # Efecto de fondo
    if ganado:
        dibujar_gradiente_radial((ANCHO//2, ALTO//2), 300, COLORS["verde"], COLORS["fondo_oscuro"])
    else:
        dibujar_gradiente_radial((ANCHO//2, ALTO//2), 300, COLORS["rojo"], COLORS["fondo_oscuro"])
    
    # Mensaje principal
    if ganado:
        texto_resultado = "¡VICTORIA!"
        color_resultado = COLORS["verde_neon"]
        audio.reproducir("victoria", 8)
    else:
        texto_resultado = "DERROTA"
        color_resultado = COLORS["rojo_neon"]
    
    dibujar_texto_3d(texto_resultado, fuentes.obtener(120), color_resultado, 
                     ANCHO//2 - 300, 100, 8)
    
    # Información
    if ganado:
        info_texto = [
            f"💰 RECOMPENSA: {juego.puntuacion_nivel + max(0, juego.tiempo_restante) * 2 + juego.racha_actual * 10}",
            f"⏱️ TIEMPO RESTANTE: {juego.tiempo_restante}s",
            f"🔥 RACHA ACTUAL: {juego.racha_actual}",
            f"💎 TOTAL PUNTOS: {juego.puntuacion_total}"
        ]
    else:
        info_texto = [
            f"❌ RESPUESTA CORRECTA: {juego.respuesta_actual}",
            f"💔 VIDAS RESTANTES: {juego.vidas}",
            f"💎 TOTAL PUNTOS: {juego.puntuacion_total}"
        ]
    
    y_info = 300
    for linea in info_texto:
        texto_info = fuentes.obtener(36).render(linea, True, COLORS["blanco"])
        texto_rect = texto_info.get_rect(center=(ANCHO//2, y_info))
        pantalla.blit(texto_info, texto_rect)
        y_info += 50
    
    # Botones
    boton_siguiente = pygame.Rect(ANCHO//2 - 300, 500, 250, 70)
    boton_menu = pygame.Rect(ANCHO//2 + 50, 500, 250, 70)
    
    if ganado:
        niveles_mundo = mundos[juego.mundo_actual]["niveles"]
        if juego.nivel_actual < max(niveles_mundo.keys()):
            texto_boton = "SIGUIENTE NIVEL →"
        elif juego.mundo_actual < max(mundos.keys()):
            texto_boton = "SIGUIENTE MUNDO →"
        else:
            texto_boton = "🎉 ¡FELICIDADES! 🎉"
    else:
        if juego.vidas <= 0:
            texto_boton = "REINTENTAR (VIDAS 0)"
            juego.vidas = 3
        else:
            texto_boton = "REINTENTAR"
    
    hover_siguiente = boton_siguiente.collidepoint(pygame.mouse.get_pos())
    hover_menu = boton_menu.collidepoint(pygame.mouse.get_pos())
    
    dibujar_boton_ultra(boton_siguiente, COLORS["verde"], texto_boton, hover_siguiente)
    dibujar_boton_ultra(boton_menu, COLORS["azul"], "MENÚ PRINCIPAL", hover_menu)
    
    return boton_siguiente, boton_menu

def dibujar_pantalla_logros(juego):
    pantalla.fill(COLORS["fondo_oscuro"])
    
    titulo = fuentes.obtener(72).render("🏆 LOGROS", True, COLORS["dorado"])
    titulo_rect = titulo.get_rect(center=(ANCHO//2, 50))
    pantalla.blit(titulo, titulo_rect)
    
    # Botón volver
    boton_volver = pygame.Rect(50, 50, 150, 50)
    hover_volver = boton_volver.collidepoint(pygame.mouse.get_pos())
    dibujar_boton_ultra(boton_volver, COLORS["rojo"], "← VOLVER", hover_volver)
    
    # Mostrar logros
    y_inicial = 120
    completados = 0
    
    for logro_id, logro_data in logros.items():
        completado = logro_id in juego.logros_completados
        
        logro_rect = pygame.Rect(100, y_inicial, ANCHO - 200, 80)
        
        if completado:
            color_fondo = COLORS["fondo_medio"]
            color_borde = COLORS["dorado"]
            completados += 1
        else:
            color_fondo = (30, 30, 40)
            color_borde = COLORS["gris"]
        
        pygame.draw.rect(pantalla, color_fondo, logro_rect, border_radius=15)
        pygame.draw.rect(pantalla, color_borde, logro_rect, 3, border_radius=15)
        
        # Icono
        icono = logro_data["icono"]
        texto_icono = fuentes.obtener(36).render(icono, True, color_borde)
        pantalla.blit(texto_icono, (120, y_inicial + 20))
        
        # Nombre
        texto_nombre = fuentes.obtener(30).render(logro_data["nombre"], True, COLORS["blanco"])
        pantalla.blit(texto_nombre, (180, y_inicial + 15))
        
        # Descripción
        texto_desc = fuentes.obtener(20).render(logro_data["descripcion"], True, COLORS["gris_claro"])
        pantalla.blit(texto_desc, (180, y_inicial + 45))
        
        # Recompensa
        if not completado:
            texto_recomp = fuentes.obtener(24).render(f"💰 {logro_data['recompensa']}", True, COLORS["dorado"])
            recomp_rect = texto_recomp.get_rect(center=(ANCHO - 200, y_inicial + 40))
            pantalla.blit(texto_recomp, recomp_rect)
        else:
            texto_check = fuentes.obtener(36).render("✅", True, COLORS["verde"])
            pantalla.blit(texto_check, (ANCHO - 200, y_inicial + 20))
        
        y_inicial += 90
        if y_inicial > ALTO - 100:
            break
    
    # Estadísticas de logros
    stats_texto = f"LOGROS COMPLETADOS: {completados}/{len(logros)}"
    texto_stats = fuentes.obtener(30).render(stats_texto, True, COLORS["blanco"])
    stats_rect = texto_stats.get_rect(center=(ANCHO//2, ALTO - 50))
    pantalla.blit(texto_stats, stats_rect)
    
    return boton_volver

def dibujar_pantalla_tienda(juego):
    pantalla.fill(COLORS["fondo_oscuro"])
    
    titulo = fuentes.obtener(72).render("🛒 TIENDA DE POWER-UPS", True, COLORS["dorado"])
    titulo_rect = titulo.get_rect(center=(ANCHO//2, 50))
    pantalla.blit(titulo, titulo_rect)
    
    # Monedas del jugador
    texto_monedas = fuentes.obtener(36).render(f"💰 TUS MONEDAS: {juego.monedas}", True, COLORS["dorado"])
    pantalla.blit(texto_monedas, (ANCHO - 300, 50))
    
    # Botón volver
    boton_volver = pygame.Rect(50, 50, 150, 50)
    hover_volver = boton_volver.collidepoint(pygame.mouse.get_pos())
    dibujar_boton_ultra(boton_volver, COLORS["rojo"], "← VOLVER", hover_volver)
    
    # Artículos de la tienda
    botones_compra = []
    articulos = [
        ("🔍 PISTA EXTRA", "pista", 100, COLORS["azul"], "Revela una letra"),
        ("⏱️ TIEMPO EXTRA", "tiempo", 150, COLORS["verde"], "+30 segundos"),
        ("✨ LETRA MÁGICA", "letra", 200, COLORS["morado"], "Aparecen 2 letras extra"),
        ("⚡ SALTEAR", "saltear", 500, COLORS["rojo"], "Completa el nivel automáticamente"),
        ("❤️ VIDA EXTRA", "vida", 300, COLORS["rojo_neon"], "+1 vida"),
        ("🎁 CAJA MISTERIOSA", "caja", 1000, COLORS["dorado"], "¿Qué contendrá?")
    ]
    
    x_inicial = 150
    y_inicial = 150
    ancho_tarjeta = 300
    alto_tarjeta = 250
    
    for i, (nombre, key, precio, color, desc) in enumerate(articulos):
        fila = i // 3
        columna = i % 3
        x = x_inicial + columna * (ancho_tarjeta + 50)
        y = y_inicial + fila * (alto_tarjeta + 50)
        
        if y + alto_tarjeta < ALTO - 100:
            tarjeta_rect = pygame.Rect(x, y, ancho_tarjeta, alto_tarjeta)
            hover = tarjeta_rect.collidepoint(pygame.mouse.get_pos())
            puede_comprar = juego.monedas >= precio
            
            # Sombra
            pygame.draw.rect(pantalla, (0, 0, 0, 100), 
                            (x + 10, y + 10, ancho_tarjeta, alto_tarjeta), border_radius=20)
            
            # Fondo
            color_fondo = color if puede_comprar else COLORS["gris"]
            pygame.draw.rect(pantalla, color_fondo, tarjeta_rect, border_radius=20)
            pygame.draw.rect(pantalla, COLORS["blanco"], tarjeta_rect, 3, border_radius=20)
            
            # Efecto hover
            if hover and puede_comprar:
                brillo_surf = pygame.Surface((ancho_tarjeta, alto_tarjeta), pygame.SRCALPHA)
                brillo_surf.fill((255, 255, 255, 30))
                pantalla.blit(brillo_surf, tarjeta_rect)
            
            # Nombre
            texto_nombre = fuentes.obtener(28).render(nombre, True, COLORS["blanco"])
            nombre_rect = texto_nombre.get_rect(center=(x + ancho_tarjeta//2, y + 50))
            pantalla.blit(texto_nombre, nombre_rect)
            
            # Descripción
            texto_desc = fuentes.obtener(18).render(desc, True, COLORS["gris_claro"])
            desc_rect = texto_desc.get_rect(center=(x + ancho_tarjeta//2, y + 100))
            pantalla.blit(texto_desc, desc_rect)
            
            # Precio
            texto_precio = fuentes.obtener(30).render(f"💰 {precio}", True, COLORS["dorado"])
            precio_rect = texto_precio.get_rect(center=(x + ancho_tarjeta//2, y + 160))
            pantalla.blit(texto_precio, precio_rect)
            
            # Botón comprar
            boton_comprar = pygame.Rect(x + 50, y + 190, 200, 40)
            color_boton = COLORS["verde"] if puede_comprar else COLORS["gris"]
            dibujar_boton_ultra(boton_comprar, color_boton, "COMPRAR", 
                               hover and puede_comprar, puede_comprar)
            
            if puede_comprar:
                botones_compra.append((boton_comprar, key, precio))
    
    return botones_compra, boton_volver

def dibujar_pantalla_opciones(juego):
    pantalla.fill(COLORS["fondo_oscuro"])
    
    titulo = fuentes.obtener(72).render("⚙️ OPCIONES", True, COLORS["azul"])
    titulo_rect = titulo.get_rect(center=(ANCHO//2, 50))
    pantalla.blit(titulo, titulo_rect)
    
    # Botón volver
    boton_volver = pygame.Rect(50, 50, 150, 50)
    hover_volver = boton_volver.collidepoint(pygame.mouse.get_pos())
    dibujar_boton_ultra(boton_volver, COLORS["rojo"], "← VOLVER", hover_volver)
    
    # Controles deslizantes
    opciones = [
        ("🎵 VOLUMEN MÚSICA", config.datos["volumen_musica"], 200, "musica"),
        ("🔊 VOLUMEN EFECTOS", config.datos["volumen_efectos"], 300, "efectos"),
    ]
    
    for texto, valor, y, key in opciones:
        texto_label = fuentes.obtener(36).render(texto, True, COLORS["blanco"])
        pantalla.blit(texto_label, (300, y))
        
        # Barra
        barra_rect = pygame.Rect(700, y + 10, 400, 20)
        pygame.draw.rect(pantalla, COLORS["gris_oscuro"], barra_rect, border_radius=10)
        
        ancho_llenado = int(400 * valor)
        barra_llenado = pygame.Rect(700, y + 10, ancho_llenado, 20)
        pygame.draw.rect(pantalla, COLORS["azul"], barra_llenado, border_radius=10)
        
        texto_porcentaje = fuentes.obtener(24).render(f"{int(valor * 100)}%", True, COLORS["blanco"])
        pantalla.blit(texto_porcentaje, (1110, y + 5))
    
    # Checkboxes
    checkboxes = []
    
    # Música activada
    checkbox_musica = pygame.Rect(300, 400, 40, 40)
    pygame.draw.rect(pantalla, COLORS["blanco"], checkbox_musica, 3)
    if config.datos["musica_activada"]:
        pygame.draw.line(pantalla, COLORS["verde"], (310, 420), (330, 440), 5)
        pygame.draw.line(pantalla, COLORS["verde"], (330, 440), (370, 390), 5)
    texto_musica = fuentes.obtener(30).render("MÚSICA ACTIVADA", True, COLORS["blanco"])
    pantalla.blit(texto_musica, (360, 400))
    checkboxes.append(("musica", checkbox_musica))
    
    # Efectos activados
    checkbox_efectos = pygame.Rect(300, 470, 40, 40)
    pygame.draw.rect(pantalla, COLORS["blanco"], checkbox_efectos, 3)
    if config.datos["efectos_activados"]:
        pygame.draw.line(pantalla, COLORS["verde"], (310, 490), (330, 510), 5)
        pygame.draw.line(pantalla, COLORS["verde"], (330, 510), (370, 460), 5)
    texto_efectos = fuentes.obtener(30).render("EFECTOS ACTIVADOS", True, COLORS["blanco"])
    pantalla.blit(texto_efectos, (360, 470))
    checkboxes.append(("efectos", checkbox_efectos))
    
    # Pantalla completa
    checkbox_pantalla = pygame.Rect(300, 540, 40, 40)
    pygame.draw.rect(pantalla, COLORS["blanco"], checkbox_pantalla, 3)
    if config.datos["pantalla_completa"]:
        pygame.draw.line(pantalla, COLORS["verde"], (310, 560), (330, 580), 5)
        pygame.draw.line(pantalla, COLORS["verde"], (330, 580), (370, 530), 5)
    texto_pantalla = fuentes.obtener(30).render("PANTALLA COMPLETA", True, COLORS["blanco"])
    pantalla.blit(texto_pantalla, (360, 540))
    checkboxes.append(("pantalla", checkbox_pantalla))
    
    # Botón guardar
    boton_guardar = pygame.Rect(ANCHO//2 - 100, 650, 200, 60)
    hover_guardar = boton_guardar.collidepoint(pygame.mouse.get_pos())
    dibujar_boton_ultra(boton_guardar, COLORS["verde"], "GUARDAR", hover_guardar)
    
    return boton_volver, boton_guardar, checkboxes, opciones

def dividir_texto(texto, max_caracteres):
    palabras = texto.split()
    lineas = []
    linea_actual = ""
    
    for palabra in palabras:
        # FIX #3: Manejar palabras muy largas (más largas que max_caracteres)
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

def dibujar_notificaciones():
    for efecto in efectos_activos[:]:
        if efecto["tipo"] == "notificacion":
            alpha = min(255, efecto.get("alpha", 255))
            
            # Fondo
            s = pygame.Surface((600, 60), pygame.SRCALPHA)
            s.fill((0, 0, 0, 180))
            
            # Texto
            texto = fuentes.obtener(30).render(efecto["texto"], True, efecto["color"])
            texto_rect = texto.get_rect(center=(300, 30))
            s.blit(texto, texto_rect)
            
            s.set_alpha(alpha)
            pantalla.blit(s, (ANCHO//2 - 300, efecto["y"]))
            
            efecto["duracion"] -= 1
            efecto["alpha"] = max(0, efecto["alpha"] - 2)
            
            if efecto["duracion"] <= 0:
                efectos_activos.remove(efecto)

# =============================================================================
# BUCLE PRINCIPAL
# =============================================================================
def main():
    # FIX #2: Las variables de pantalla se modifican durante resize;
    # declararlas globales al inicio del método evita errores de sintaxis
    global ANCHO, ALTO, pantalla, particulas

    juego = JuegoWorldCross()
    reloj = pygame.time.Clock()
    running = True
    tiempo_splash = pygame.time.get_ticks()
    
    # Variables para controles
    arrastrando_volumen = None
    
    while running:
        tiempo_actual = pygame.time.get_ticks()
        mouse_pos = pygame.mouse.get_pos()
        
        # Actualizar partículas
        particulas = [p for p in particulas if p.update()]
        
        # Actualizar juego
        juego.update()
        
        # Dibujar según pantalla
        if juego.pantalla_actual == "splash":
            if dibujar_pantalla_splash(juego):
                if tiempo_actual - tiempo_splash > 3000:
                    juego.pantalla_actual = "menu"
        
        elif juego.pantalla_actual == "menu":
            botones = dibujar_pantalla_menu(juego)
            dibujar_barra_superior(juego)
        
        elif juego.pantalla_actual == "seleccion_mundo":
            botones_mundo, boton_volver = dibujar_pantalla_mundos(juego)
            dibujar_barra_superior(juego)
        
        elif juego.pantalla_actual == "seleccion_nivel":
            botones_nivel, boton_volver = dibujar_pantalla_niveles(juego)
            dibujar_barra_superior(juego)
        
        elif juego.pantalla_actual == "juego":
            # Actualizar tiempo
            if tiempo_actual - juego.ultimo_tiempo > 1000:
                juego.tiempo_restante -= 1
                juego.ultimo_tiempo = tiempo_actual
                
                if juego.tiempo_restante <= 0:
                    juego.pantalla_actual = "resultado"
                    juego.resultado_ganado = False
            
            botones_letras, boton_borrar, boton_enviar = dibujar_pantalla_juego(juego)
            dibujar_barra_superior(juego)
        
        elif juego.pantalla_actual == "resultado":
            if 'resultado_ganado' not in juego.__dict__:
                juego.resultado_ganado = False
            boton_siguiente, boton_menu = dibujar_pantalla_resultado(juego, juego.resultado_ganado)
            dibujar_barra_superior(juego)
        
        elif juego.pantalla_actual == "logros":
            boton_volver = dibujar_pantalla_logros(juego)
            dibujar_barra_superior(juego)
        
        elif juego.pantalla_actual == "tienda":
            botones_compra, boton_volver = dibujar_pantalla_tienda(juego)
            dibujar_barra_superior(juego)
        
        elif juego.pantalla_actual == "opciones":
            boton_volver, boton_guardar, checkboxes, opciones = dibujar_pantalla_opciones(juego)
            dibujar_barra_superior(juego)
        
        # Dibujar partículas y notificaciones
        for particula in particulas:
            particula.draw(pantalla)
        
        dibujar_notificaciones()
        
        # Manejar eventos
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                juego.guardar_progreso()
                config.guardar()
                running = False
            
            if evento.type == pygame.USEREVENT + 1:
                audio.reanudar_musica()
            
            if evento.type == pygame.VIDEORESIZE and not config.datos["pantalla_completa"]:
                # ANCHO, ALTO y pantalla ya son globales declarados arriba
                ANCHO, ALTO = evento.w, evento.h
                pantalla = pygame.display.set_mode((ANCHO, ALTO), pygame.RESIZABLE)
            
            if evento.type == pygame.MOUSEBUTTONDOWN:
                if juego.pantalla_actual == "menu":
                    for rect, accion in botones:
                        if rect.collidepoint(mouse_pos):
                            if accion == "jugar":
                                juego.pantalla_actual = "seleccion_mundo"
                            elif accion == "logros":
                                juego.pantalla_actual = "logros"
                            elif accion == "tienda":
                                juego.pantalla_actual = "tienda"
                            elif accion == "opciones":
                                juego.pantalla_actual = "opciones"
                            elif accion == "salir":
                                juego.guardar_progreso()
                                config.guardar()
                                running = False
                            audio.reproducir("click", 9)
                
                elif juego.pantalla_actual == "seleccion_mundo":
                    if boton_volver.collidepoint(mouse_pos):
                        juego.pantalla_actual = "menu"
                        audio.reproducir("click", 9)
                    
                    for mundo_id, rect, disponible in botones_mundo:
                        if rect.collidepoint(mouse_pos) and disponible:
                            juego.mundo_actual = mundo_id
                            juego.pantalla_actual = "seleccion_nivel"
                            audio.reproducir("click", 9)
                
                elif juego.pantalla_actual == "seleccion_nivel":
                    if boton_volver.collidepoint(mouse_pos):
                        juego.pantalla_actual = "seleccion_mundo"
                        audio.reproducir("click", 9)
                    
                    for nivel_id, x, y, radio, disponible in botones_nivel:
                        distancia = math.sqrt((mouse_pos[0] - x)**2 + (mouse_pos[1] - y)**2)
                        if distancia <= radio and disponible:
                            juego.nivel_actual = nivel_id
                            juego.inicializar_nivel(juego.mundo_actual, juego.nivel_actual)
                            juego.pantalla_actual = "juego"
                            juego.ultimo_tiempo = pygame.time.get_ticks()
                            audio.reproducir("click", 9)
                
                elif juego.pantalla_actual == "juego":
                    # Letras
                    for letra, x, y, radio in botones_letras:
                        if isinstance(letra, str) and letra.startswith("power_"):
                            # Power-up
                            distancia = math.sqrt((mouse_pos[0] - x)**2 + (mouse_pos[1] - y)**2)
                            if distancia <= radio:
                                power_tipo = letra.replace("power_", "")
                                juego.usar_powerup(power_tipo)
                        else:
                            # Letra normal
                            distancia = math.sqrt((mouse_pos[0] - x)**2 + (mouse_pos[1] - y)**2)
                            if distancia <= radio:
                                juego.seleccionar_letra(letra)
                    
                    # Botones de control
                    if boton_borrar.collidepoint(mouse_pos):
                        juego.eliminar_ultima_letra()
                    
                    if boton_enviar.collidepoint(mouse_pos):
                        resultado = juego.verificar_respuesta()
                        if resultado == True:
                            juego.resultado_ganado = True
                            juego.pantalla_actual = "resultado"
                        elif resultado == False:
                            if juego.vidas <= 0:
                                juego.resultado_ganado = False
                                juego.pantalla_actual = "resultado"
                        elif resultado == "game_over":
                            juego.resultado_ganado = False
                            juego.pantalla_actual = "resultado"
                
                elif juego.pantalla_actual == "resultado":
                    if boton_siguiente.collidepoint(mouse_pos):
                        if juego.resultado_ganado:
                            # Ir al siguiente nivel/mundo
                            niveles_mundo = mundos[juego.mundo_actual]["niveles"]
                            if juego.nivel_actual < max(niveles_mundo.keys()):
                                juego.nivel_actual += 1
                                juego.inicializar_nivel(juego.mundo_actual, juego.nivel_actual)
                                juego.pantalla_actual = "juego"
                            elif juego.mundo_actual < max(mundos.keys()):
                                juego.mundo_actual += 1
                                juego.nivel_actual = 1
                                juego.inicializar_nivel(juego.mundo_actual, juego.nivel_actual)
                                juego.pantalla_actual = "juego"
                            else:
                                juego.mostrar_notificacion("🎉 ¡FELICIDADES! COMPLETASTE TODO 🎉", COLORS["dorado"], 300)
                                juego.pantalla_actual = "menu"
                        else:
                            # Reintentar mismo nivel
                            juego.vidas = 3
                            juego.inicializar_nivel(juego.mundo_actual, juego.nivel_actual)
                            juego.pantalla_actual = "juego"
                        audio.reproducir("click", 9)
                    
                    if boton_menu.collidepoint(mouse_pos):
                        juego.vidas = 3
                        juego.pantalla_actual = "menu"
                        audio.reproducir("click", 9)
                
                elif juego.pantalla_actual == "logros":
                    if boton_volver.collidepoint(mouse_pos):
                        juego.pantalla_actual = "menu"
                        audio.reproducir("click", 9)
                
                elif juego.pantalla_actual == "tienda":
                    if boton_volver.collidepoint(mouse_pos):
                        juego.pantalla_actual = "menu"
                        audio.reproducir("click", 9)
                    
                    for boton, key, precio in botones_compra:
                        if boton.collidepoint(mouse_pos) and juego.monedas >= precio:
                            juego.monedas -= precio
                            
                            if key == "vida":
                                juego.vidas += 1
                                juego.mostrar_notificacion("❤️ +1 VIDA", COLORS["rojo"], 120)
                            elif key == "caja":
                                premio = random.choice([100, 200, 300, 500, "pista", "tiempo", "letra"])
                                if isinstance(premio, int):
                                    juego.monedas += premio
                                    juego.mostrar_notificacion(f"🎁 +{premio} MONEDAS", COLORS["dorado"], 120)
                                else:
                                    juego.power_ups[premio] = juego.power_ups.get(premio, 0) + 1
                                    juego.mostrar_notificacion(f"🎁 POWER-UP: {premio}", COLORS["morado"], 120)
                            else:
                                juego.power_ups[key] = juego.power_ups.get(key, 0) + 1
                                juego.mostrar_notificacion(f"✨ +1 {key}", COLORS["verde"], 120)
                            
                            audio.reproducir("moneda", 10)
                            juego.guardar_progreso()
                
                elif juego.pantalla_actual == "opciones":
                    if boton_volver.collidepoint(mouse_pos):
                        juego.pantalla_actual = "menu"
                        audio.reproducir("click", 9)
                    
                    if boton_guardar.collidepoint(mouse_pos):
                        config.guardar()
                        juego.mostrar_notificacion("⚙️ CONFIGURACIÓN GUARDADA", COLORS["verde"], 120)
                        audio.reproducir("click", 9)
                    
                    for key, rect in checkboxes:
                        if rect.collidepoint(mouse_pos):
                            if key == "musica":
                                config.datos["musica_activada"] = not config.datos["musica_activada"]
                                if config.datos["musica_activada"]:
                                    mixer.music.set_volume(config.datos["volumen_musica"])
                                    mixer.music.unpause()
                                else:
                                    mixer.music.set_volume(0)
                            elif key == "efectos":
                                config.datos["efectos_activados"] = not config.datos["efectos_activados"]
                            elif key == "pantalla":
                                config.datos["pantalla_completa"] = not config.datos["pantalla_completa"]
                                if config.datos["pantalla_completa"]:
                                    pantalla = pygame.display.set_mode((ANCHO, ALTO), pygame.FULLSCREEN)
                                else:
                                    pantalla = pygame.display.set_mode((ANCHO, ALTO), pygame.RESIZABLE)
                            audio.reproducir("click", 9)
                    
                    # Controles deslizantes de volumen
                    for texto, valor, y, key in opciones:
                        barra_rect = pygame.Rect(700, y + 10, 400, 20)
                        if barra_rect.collidepoint(mouse_pos):
                            nuevo_volumen = (mouse_pos[0] - 700) / 400
                            nuevo_volumen = max(0, min(1, nuevo_volumen))
                            
                            if key == "musica":
                                config.datos["volumen_musica"] = nuevo_volumen
                                audio.set_volumen_musica(nuevo_volumen)
                            else:
                                config.datos["volumen_efectos"] = nuevo_volumen
                                audio.set_volumen_efectos(nuevo_volumen)
            
            if evento.type == pygame.MOUSEMOTION:
                if arrastrando_volumen:
                    for texto, valor, y, key in opciones:
                        barra_rect = pygame.Rect(700, y + 10, 400, 20)
                        if barra_rect.collidepoint(mouse_pos):
                            nuevo_volumen = (mouse_pos[0] - 700) / 400
                            nuevo_volumen = max(0, min(1, nuevo_volumen))
                            
                            if key == arrastrando_volumen:
                                if key == "musica":
                                    config.datos["volumen_musica"] = nuevo_volumen
                                    audio.set_volumen_musica(nuevo_volumen)
                                else:
                                    config.datos["volumen_efectos"] = nuevo_volumen
                                    audio.set_volumen_efectos(nuevo_volumen)
            
            if evento.type == pygame.MOUSEBUTTONUP:
                arrastrando_volumen = None
        
        pygame.display.update()
        reloj.tick(60)

def dibujar_barra_superior(juego):
    # Barra superior
    barra_rect = pygame.Rect(0, 0, ANCHO, 80)
    for i in range(barra_rect.height):
        color = tuple(int(COLORS["fondo_oscuro"][j] * (1 - i/80) + COLORS["fondo_medio"][j] * (i/80)) 
                     for j in range(3))
        pygame.draw.line(pantalla, color, (0, i), (ANCHO, i))
    
    pygame.draw.line(pantalla, COLORS["azul"], (0, 80), (ANCHO, 80), 3)
    
    # Monedas
    pygame.draw.circle(pantalla, COLORS["dorado"], (100, 40), 20)
    texto_monedas = fuentes.obtener(30).render(f"{juego.monedas}", True, COLORS["dorado"])
    pantalla.blit(texto_monedas, (130, 25))
    
    # Puntuación
    texto_puntos = fuentes.obtener(30).render(f"🏆 {juego.puntuacion_total}", True, COLORS["blanco"])
    pantalla.blit(texto_puntos, (250, 25))
    
    # Racha
    if juego.racha_actual > 0:
        color_racha = COLORS["naranja"] if juego.racha_actual < 5 else COLORS["dorado"] if juego.racha_actual < 10 else COLORS["rojo_neon"]
        texto_racha = fuentes.obtener(30).render(f"🔥 {juego.racha_actual}", True, color_racha)
        pantalla.blit(texto_racha, (450, 25))
    
    # Vidas
    for i in range(juego.vidas):
        x = 600 + i * 40
        pygame.draw.circle(pantalla, COLORS["rojo"], (x, 40), 15)
        pygame.draw.circle(pantalla, COLORS["blanco"], (x, 40), 15, 2)
    
    # Mundo y nivel actual
    if juego.pantalla_actual in ["juego", "resultado"] and juego.mundo_actual in mundos:
        texto_mundo = fuentes.obtener(30).render(
            f"{mundos[juego.mundo_actual]['icono']} {mundos[juego.mundo_actual]['nombre_corto']} {juego.nivel_actual}", 
            True, mundos[juego.mundo_actual]['color']
        )
        pantalla.blit(texto_mundo, (800, 25))
    
    # Tiempo
    if juego.pantalla_actual == "juego":
        minutos = juego.tiempo_restante // 60
        segundos = juego.tiempo_restante % 60
        color_tiempo = COLORS["verde"] if juego.tiempo_restante > 30 else COLORS["naranja"] if juego.tiempo_restante > 10 else COLORS["rojo"]
        texto_tiempo = fuentes.obtener(36).render(f"⏱️ {minutos:02d}:{segundos:02d}", True, color_tiempo)
        pantalla.blit(texto_tiempo, (ANCHO - 200, 20))

if __name__ == "__main__":
    main()
    pygame.quit()