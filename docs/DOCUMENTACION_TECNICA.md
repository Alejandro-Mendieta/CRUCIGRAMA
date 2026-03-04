# 📚 DOCUMENTACIÓN TÉCNICA COMPLETA

## 1. ARQUITECTURA GENERAL

### Estructura de Carpetas Sugerida
```
Crucigrama/
├── App.py                           # Archivo principal
├── config_worldcross.json           # Configuración del juego
├── save_worldcross.json             # Progreso del jugador
├── progreso_worldcross.json         # Datos de progreso (aparentemente duplicado)
├── Readme.md
├── assets/
│   ├── Musica/
│   │   ├── Musica-De-Fondo.wav
│   │   ├── correcto.wav
│   │   ├── incorrecto.wav
│   │   ├── ganador.wav
│   │   ├── perdedor.wav
│   │   ├── mundo_completo.wav
│   │   └── intro.wav
│   └── Style/
│       ├── Montserrat-SemiBold.ttf
│       ├── Montserrat-Light.ttf
│       └── Montserrat-Bold.ttf
│
└── docs/
    ├── ANALISIS_BUGS_Y_ISSUES.md
    ├── MEJORAS_PROPUESTAS.md
    ├── DOCUMENTACION_TECNICA.md
    └── GUIA_DESARROLLO.md
```

---

## 2. MÓDULOS PRINCIPALES

### Módulo 1: CONFIGURACIÓN (líneas 24-71)
**Clase:** `Configuracion`
**Responsabilidad:** Cargar y guardar configuración del juego

**Parámetros guardados:**
- `volumen_musica` (0.0-1.0, default: 0.7)
- `volumen_efectos` (0.0-1.0, default: 0.8)
- `musica_activada` (bool, default: True)
- `efectos_activados` (bool, default: True)
- `pantalla_completa` (bool, default: False)
- `calidad_grafica` (str: "baja"/"media"/"alta", default: "alta")
- `idioma` (str, default: "es")
- `controles` (str, default: "mouse")
- `dificultad_predeterminada` (str, default: "normal")
- `notificaciones` (bool, default: True)
- `animaciones` (bool, default: True)
- `antialiasing` (bool, default: True)
- `vsync` (bool, default: True)
- `fps_limite` (int, default: 60)

**Métodos:**
- `cargar()`: Carga de archivo JSON
- `guardar()`: Guarda a archivo JSON

---

### Módulo 2: SISTEMA DE FUENTES (líneas 111-154)
**Clase:** `Fuentes`
**Responsabilidad:** Cachear y gestionar fuentes de texto

**Tamaños soportados:**
- 24, 30, 36, 48, 60, 72, 96, 120, 144, 160, 180, 200

**Estilos soportados:**
- "normal" (SemiBold)
- "light" (Light)
- "bold" (Bold)

**Métodos:**
- `cargar_todas()`: Carga todos los tamaños/estilos
- `obtener(tam, estilo="normal")`: Retorna fuente apropiada

**Nota:** Fallback a pygame.font.Font si los TTF no existen

---

### Módulo 3: SISTEMA DE PARTÍCULAS (líneas 159-249)
**Clase:** `ParticulaAvanzada`
**Responsabilidad:** Crear y actualizar partículas visuales

**Tipos de partículas:**
- "confeti" (colorido, cae)
- "circulo" (círculo sólido)
- "estrella" (forma de estrella)
- "corazon" (forma de corazón)

**Características:**
- Física realista (gravedad, aceleración)
- Rotación y oscilación
- Efectos de luz (brillo, fuego, hielo, magia)
- Opacidad variable (fade out)
- Tamaño variable dinámicamente

**Métodos:**
- `generar_puntos()`: Crea la geometría de la partícula
- `update()`: Actualiza posición, rotación, opacidad
- `draw(pantalla)`: Dibuja en pantalla

---

### Módulo 4: SISTEMA DE AUDIO (líneas 252-341)
**Clase:** `GestorAudioProfesional`
**Responsabilidad:** Gestionar música y efectos de sonido

**Canales:** Soporta hasta 8 canales de audio simultáneo

**Sonidos disponibles:**
- "correcto" (cuando el jugador selecciona una letra correcta)
- "incorrecto" (respuesta incorrecta)
- "ganador" (completa un nivel)
- "perdedor" (pierde un nivel)
- "mundo_completo" (completa un mundo)
- "intro" (sonido de introducción)

**Métodos principales:**
- `reproducir(nombre, canal_especifico=None)`: Toca un efecto
- `reproducir_musica(nombre, loop=True)`: Cambia música de fondo
- `set_volumen_musica(volumen)`: Ajusta volumen de música
- `set_volumen_efectos(volumen)`: Ajusta volumen de efectos
- `reanudar_musica()`: Resume music después de pausa

**Nota:** Los archivos de audio deben estar en `assets/Musica/`

---

### Módulo 5: SISTEMA DE PARTÍCULAS GLOBAL (líneas 344-385)
**Función:** `crear_particulas_avanzadas(x, y, cantidad, tipo, radio, explosion)`
**Responsabilidad:** Spawn de partículas en masa

**Parámetros:**
- `x, y`: Centro de spawn
- `cantidad`: Número de partículas
- `tipo`: "confeti"/"error"/"exito"/"magia"/"fuego"/"hielo"/"oro"
- `radio`: Área de dispersión
- `explosion`: Si es True, las partículas se dispersan en forma de explosión

**Paletas de colores:**
```python
"confeti": [Dorado, Rojo, Azul, Verde, Morado]
"error": [Rojo, Rojo Oscuro, Rojo Neon]
"exito": [Verde, Verde Neon, Dorado]
"magia": [Morado, Azul Neon, Morado Claro]
"fuego": [Rojo, Naranja, Dorado]
"hielo": [Azul, Azul Claro, Blanco]
"oro": [Dorado, Dorado Oscuro, Amarillo]
```

---

### Módulo 6: ESTRUCTURA DE MUNDOS (líneas 388-595)
**Estructura de datos:** Diccionario `mundos`
**Responsabilidad:** Define todos los mundos, niveles y preguntas

**Campos de Mundo:**
- `id`: Identificador único (1-5)
- `nombre`: Nombre completo con emoji
- `nombre_corto`: Nombre abreviado
- `color`, `color_secundario`, `color_terciario`: Esquema de colores
- `icono`: Emoji representativo
- `descripcion`: Descripción breve
- `historia`: Historia del mundo
- `jefe_final`: Nombre del boss final
- `jefe_final_nombre`: Nombre del personaje histórico
- `requisito_mundo`: ID del mundo anterior que completa
- `requiere_monedas`: Monedas necesarias (optional)
- `requiere_todos`: Si necesita completar todos los mundos anteriores
- `niveles`: Diccionario de niveles

**Campos de Nivel:**
- `pregunta`: Enunciado de la pregunta
- `respuesta`: Respuesta en mayúsculas
- `pista`: Pista principal
- `pista_extra`: Pista adicional
- `dificultad`: 1-5 (1=fácil, 5=expertso)
- `recompensa_base`: Puntos base
- `tiempo`: Segundos disponibles
- `tipo`: "normal"/"jefe"
- `logro`: ID del logro asociado (optional)
- `imagen`: Nombre de imagen (optional)

**Mundos existentes:**
1. **AMANECER DIGITAL** - Tecnología moderna
2. **RENACIMIENTO ARTÍSTICO** - Arte y cultura
3. **REVOLUCIÓN CIENTÍFICA** - Ciencia y descubrimientos
4. **PODER DE LA ENERGÍA** - Mundo secreto (1000 monedas)
5. **MISTERIOS DEL COSMOS** - Mundo épico (todos completados)

---

### Módulo 7: SISTEMA DE LOGROS (líneas 598-667)
**Estructura de datos:** Diccionario `logros`
**Responsabilidad:** Define logros desbloqueables

**Campos de Logro:**
- `nombre`: Nombre con emoji
- `descripcion`: Texto descriptivo
- `recompensa`: Monedas ganadas al desbloquear
- `icono`: Emoji del logro
- `dificultad`: "fácil"/"media"/"difícil"/"épica"/"legendaria"/"secreto"
- `secreto`: Si es False, muestra descripción; si True, muestra "???"
- `condicion`: Lambda que verifica la condición (solo para secretos)

**Logros disponibles:**
1. **PRIMER PASO** - Completa 1 nivel
2. **COLECCIONISTA** - Completa 10 niveles
3. **MAESTRO SUPREMO** - Completa todos los niveles
4. **VELOZ** - Completa un nivel en <30s
5. **PERFECTO** - Completa un nivel sin errores
6. **RACHA DE 10** - 10 respuestas correctas seguidas
7. **EXPLORADOR** - Descubre todos los mundos
8. **MILLONARIO** - Acumula 5000 monedas
9. **LEYENDA** - Alcanza nivel 50
10. **MISTERIO ANTIGUO** (secreto) - Acumula 777 monedas
11. **GAMER PRO** (secreto) - Juega 24 horas acumuladas

---

### Módulo 8: CLASE PRINCIPAL JUEGO (líneas 670-1000)
**Clase:** `JuegoWorldCross`
**Responsabilidad:** Lógica principal del juego

**Atributos principales:**

```
Pantalla/Navegación:
- pantalla_actual: "splash"/"menu"/"seleccion_mundo"/"seleccion_nivel"/"juego"/"resultado"/"logros"/"tienda"/"opciones"
- mundo_actual: ID del mundo actual
- nivel_actual: ID del nivel actual

Datos de Jugador:
- niveles_completados: Lista de "M-N" completados
- puntuacion_total: Puntos acumulados
- monedas: Monedas disponibles
- vidas: Vidas restantes (default: 3)
- racha_actual: Respuestas correctas seguidas
- mejor_racha: Máxima racha histórica
- nivel_jugador: 1-50+
- exp_jugador: Experiencia actual
- exp_requerida: Experiencia para subir de nivel
- logros_completados: Lista de logros desbloqueados

Datos del Nivel:
- respuesta_actual: Respuesta correcta
- pista_actual: La pregunta
- pista_extra: Pista adicional
- letras_disponibles: Letras que puede seleccionar. **Actualización**: ahora contiene todo el alfabeto; las letras que no forman parte de la respuesta se muestran en gris para diferenciarse.
- letras_seleccionadas: Letras que ha seleccionado
- progreso_actual: Array con progreso visible. **Actualización**: ya no se dibujan subrayados; cada letra ocupa una casilla vacía que se rellena cuando el usuario la elige.
- assets_path: Directorio base para logos, íconos e imágenes del juego (e.g. `assets/logos`, `assets/mundos`)
- tiempo_restante: Segundos restantes
- puntuacion_nivel: Puntos del nivel actual
- dificultad_nivel: 1-5
- tipo_nivel: "normal"/"jefe"
- power_ups: {"pista": N, "tiempo": N, "letra": N, "saltear": N}

Efectos:
- temblor: Duración del efecto de temblor
- brillo: Duración del efecto de brillo
- efecto_especial: Efecto actual

Tiempo:
- tiempo_inicio_sesion: Cuándo comenzó la sesión
- tiempo_total_jugado: Tiempo acumulado
```

**Métodos principales:**

| Método | Descripción |
|--------|-------------|
| `__init__()` | Constructor, inicializa todo |
| `guardar_progreso()` | Guarda a JSON |
| `cargar_progreso()` | Carga de JSON |
| `inicializar_nivel()` | Prepara un nuevo nivel |
| `verificar_respuesta()` | Valida respuesta, da recompensas |
| `mundo_completado()` | Chequea si se completó mundo |
| `mundo_disponible()` | Chequea si mundo está desbloqueado |
| `nivel_disponible()` | Chequea si nivel está disponible |
| `seleccionar_letra()` | Usuario selecciona una letra |
| `eliminar_ultima_letra()` | Deshace última selección |
| `actualizar_progreso()` | Actualiza display de respuesta |
| `usar_powerup()` | Activa un power-up |
| `verificar_logros()` | Chequea logros desbloqueables |
| `completar_logro()` | Desbloquea un logro |
| `mostrar_notificacion()` | Muestra mensaje flotante |
| `update()` | Actualiza lógica del juego |

---

## 3. SISTEMA DE PANTALLAS

### Pantalla 1: SPLASH (líneas 1069-1134)
- Animación de logo con escala dinámica
- Barra de carga que avanza gradualmente
- Efecto de estrellas de fondo
- Transición a menú después de 3 segundos

### Pantalla 2: MENÚ PRINCIPAL (líneas 1136-1210)
- Estadísticas del jugador (nivel, monedas, racha, progreso)
- Barra de experiencia
- 5 botones principales: Jugar, Logros, Tienda, Opciones, Salir
- Panel de noticias con 5 notificaciones
- Mostrador de power-ups disponibles

### Pantalla 3: SELECCIÓN DE MUNDOS (líneas 1212-1238)
- Grid de tarjetas de mundos (3 columnas)
- Cada tarjeta muestra: icono, nombre, progreso, requerimientos
- Mundo bloqueado: muestra requisitos
- Botón para volver

### Pantalla 4: SELECCIÓN DE NIVELES (líneas 1240-1288)
- Header con gradiente del mundo
- Nombre del mundo y su historia
- Círculos de niveles (5 por fila)
- Colores diferenciados: completado (verde), disponible (azul), jefe (rojo), bloqueado (gris)
- Recompensas mostradas debajo de cada nivel

### Pantalla 5: JUEGO (líneas 1290-1383)
**Elementos principales:**
- Marco central con pregunta
- Espacio de respuesta en construcción
- Letras disponibles en grid
- Botones: Borrar, Enviar
- Power-ups activos
- Barra superior con: monedas, puntos, racha, vidas

**Efectos especiales:**
- Temblor si tiempo < 30s o respuesta incorrecta
- Cambio de fondo rojo si tiempo < 10s
- Brillo en letras aleatorio

### Pantalla 6: RESULTADO (líneas 1385-1457)
- Gradiente radial de victoria/derrota
- Información de recompensas o respuesta correcta
- Botones: Siguiente Nivel, Menú Principal
- Efectos visuales diferenciados por victoria/derrota

### Pantalla 7: LOGROS (líneas 1459-1511)
- Lista scrollable de todos los logros
- Nombre, descripción, icono, recompensa
- Logro completado: muestra check en oro
- Logro incompleto: muestra recompensa en gris
- Estadísticas: X/Y logros completados

### Pantalla 8: TIENDA (líneas 1513-1600)
- 6 artículos organizados en grid 3x2
- Cada artículo: nombre, descripción, precio, botón Comprar
- Visualización de monedas actuales
- Artículos no disponibles si no hay suficientes monedas

**Artículos:**
- Pista Extra (100 monedas)
- Tiempo Extra (150 monedas)
- Letra Mágica (200 monedas)
- Saltear (500 monedas)
- Vida Extra (300 monedas)
- Caja Misteriosa (1000 monedas)

### Pantalla 9: OPCIONES (líneas 1602-1707)
- Deslizadores: Volumen Música, Volumen Efectos
- Checkboxes: Música, Efectos, Pantalla Completa
- Botón Guardar
- Botón Volver

---

## 4. SISTEMA DE DIBUJO

### Funciones de Dibujo Utilidad

| Función | Propósito |
|---------|-----------|
| `dibujar_gradiente_radial()` | Gradiente desde centro hacia afuera |
| `dibujar_texto_con_borde()` | Texto con contorno negro |
| `dibujar_texto_3d()` | Efecto de profundidad bajo el texto |
| `dibujar_boton_ultra()` | Botón con gradiente y efectos |
| `dibujar_barra_progreso()` | Barra de progreso redondeada |
| `dibujar_tarjeta_mundo()` | Tarjeta del mundo en grid |
| `dibujar_circulo_nivel()` | Círculo del nivel|
| `dibujar_barra_superior()` | Barra de estadísticas superior |

---

## 5. FLUJO DE JUEGO

```
SPLASH (3s) 
    ↓
MENÚ PRINCIPAL
    ├─ JUGAR → SELECCIÓN MUNDOS
    │           ├─ Mundo no disponible (bloqueado)
    │           ├─ Mundo disponible → SELECCIÓN NIVELES
    │           │                      ├─ Nivel no disponible (bloqueado)
    │           │                      ├─ Nivel disponible → JUEGO
    │           │                      │                      ├─ Envía respuesta ✓ → RESULTADO (victoria)
    │           │                      │                      │                        ├─ Siguiente nivel (si existe)
    │           │                      │                      │                        ├─ Siguiente mundo (si existe)
    │           │                      │                      │                        └─ Menú principal
    │           │                      │                      └─ Envía respuesta ✗ o Tiempo agotado → RESULTADO (derrota)
    │           │                      │                                                 ├─ Reintentar
    │           │                      │                                                 └─ Menú principal
    │           │                      └─ Volver → SELECCIÓN MUNDOS
    │           └─ Volver → MENÚ PRINCIPAL
    │
    ├─ LOGROS → [Mostrar todos los logros]
    │             └─ Volver → MENÚ PRINCIPAL
    │
    ├─ TIENDA → [Comprar artículos]
    │            └─ Volver → MENÚ PRINCIPAL
    │
    ├─ OPCIONES → [Ajustar configuración]
    │              └─ Volver → MENÚ PRINCIPAL
    │
    └─ SALIR → [Guardar y cerrar]
```

---

## 6. FÓRMULAS DE CÁLCULO

### Recompensa por victoria
```python
bonus_tiempo = max(0, tiempo_restante) * 2
bonus_racha = racha_actual * 10
bonus_perfecto = 100 si es solo respuesta perfecta else 0
recompensa_total = puntuacion_nivel + bonus_tiempo + bonus_racha + bonus_perfecto
monedas_ganadas = recompensa_total // 10
exp_ganada = recompensa_total // 5
```

### Subida de nivel
```python
nivel_sube si: exp_jugador >= exp_requerida
exp_requerida_nueva = exp_requerida * 1.5
```

---

## 7. ARCHIVOS JSON

### config_worldcross.json
Almacena preferencias del usuario.

### save_worldcross.json
Almacena progreso del jugador.

### progreso_worldcross.json
**NOTA:** Este archivo parece ser duplicado/innecesario.

---

## 8. CONSTANTES IMPORTANTES

```python
ANCHO_BASE = 1600
ALTO_BASE = 900
FPS = 60

# Tamaños de fuente
TAMANOS_FUENTE = [24, 30, 36, 48, 60, 72, 96, 120, 144, 160, 180, 200]

# Vidas iniciales
VIDAS_INICIALES = 3

# EXP inicial por nivel
EXP_REQUERIDA_INICIAL = 100
MULTIPLICADOR_EXP = 1.5

# Duración de efectos
DURACION_NOTIFICACION = 120-300 frames
DURACION_PARTICULAS = 60-180 frames
DURACION_TEMBLOR = 15 frames
```

---

## 9. DEPENDENCIAS EXTERNAS

```
pygame==2.x (gráficos y sonido)
json (configuración)
random (aleatoriedad)
time (timing)
math (cálculos matemáticos)
os (rutas de archivos)
sys (path de recursos)
datetime (fecha/hora)
hashlib (no usado actualmente)
base64 (no usado actualmente)
```

**Nota:** hashlib y base64 importados pero no usados. Podrían ser para futuro sistema de cloud-saving.

---

## 10. CONSIDERACIONES DE RENDIMIENTO

- **Pygame DOUBLEBUF**: Usa double buffering para fluidez
- **FPS limitado a 60**: Configurado en reloj
- **Partículas limitadas**: Sin límite explícito, pero se limpian cuando duracion <= 0
- **Font caching**: Las fuentes se cachean en una clase dedicada
- **Audio precargado**: Sonidos se cargan al inicio

---

## 11. NOTAS PARA DESARROLLADORES

1. **Todas las respuestas están en MAYÚSCULAS** - Importante para comparaciones
2. **Indices de items en JSON comienzan en 1**, no en 0
3. **Monedas se almacenan como int**, puntos también
4. **El juego es completamente offline** - Sin conexión a internet requerida
5. **Los datos se guardan automáticamente** al completar niveles y comprar items
6. **El tiempo corre en tiempo real**, no en frames

