# 🌍 WORLD CROSS: EL LEGADO DE LAS PALABRAS

<div align="center">

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python&logoColor=white)](https://www.python.org/)
[![Pygame](https://img.shields.io/badge/Pygame-2.x-green?logo=pygame&logoColor=white)](https://www.pygame.org/)
[![License](https://img.shields.io/badge/License-MIT-yellow)](LICENSE)
[![Version](https://img.shields.io/badge/Version-2.0-brightgreen)](VERSION)
[![Status](https://img.shields.io/badge/Status-Production%20Ready-success)](STATUS)

Un juego educativo interactivo de crucigramas que combina **historia, cultura y tecnología** en una experiencia de juego inmersiva y emocionante.

[🎮 Características](#características) • [📥 Instalación](#instalación) • [🕹️ Guía de Juego](#guía-de-juego) • [📚 Documentación](#documentación)

</div>

---

## 🎯 Descripción General

**WORLD CROSS** es un videojuego educativo de crucigramas dinámico que lleva a los jugadores a través de 5 mundos temáticos únicos. Cada mundo ofrece niveles desafiantes donde debes adivinar palabras relacionadas con historia, tecnología, arte, ciencia y misterios del cosmos.

### 🌟 Características Destacadas

- 🌍 **5 Mundos Temáticos** con historias y personajes únicos
- 📍 **15+ Niveles** progresivos con dificultad escalable
- 🏆 **11 Logros Desbloqueables** (incluidos 2 secretos)
- ⚡ **4 Power-ups Dinámicos** para ayudarte
- 💰 **Sistema de Monedas** para comprar mejoras
- 👑 **Sistema de Niveles** con progresión de experiencia
- 🎨 **Gráficos Profesionales** con efectos visuales avanzados (assets en `assets/` permite cambiar logos e imágenes fácilmente)
- 🎵 **Audio Inmersivo** con música de fondo y efectos
- 💾 **Guardado Automático** de progreso
- 🎮 **Interfaz Intuitiva** y responsiva

---

## 📋 Requisitos del Sistema

### Mínimos
- **OS:** Windows 7+, macOS 10.12+, Linux (cualquier distro)
- **Python:** 3.8 o superior
- **RAM:** 512 MB
- **Espacio en disco:** 200 MB
- **Pantalla:** 1024x768 (mínimo)

### Recomendados
- **Python:** 3.9 o superior
- **RAM:** 2 GB
- **Espacio en disco:** 500 MB
- **Pantalla:** 1600x900 o superior
- **FPS:** 60+ para mejor experiencia

---

## 📥 Instalación

### 1️⃣ Requisitos Previos

Asegúrate de tener Python 3.8+ instalado:

```bash
python --version  # o python3 --version en Linux/Mac
```

### 2️⃣ Clonar o Descargar el Proyecto

```bash
# Clonar con Git
git clone <repository-url>
cd Crucigrama

# O descargar zip y extraer
unzip Crucigrama.zip
cd Crucigrama
```

### 3️⃣ Instalar Dependencias

```bash
# En Windows
pip install pygame

# En macOS/Linux
pip3 install pygame
```

### 4️⃣ Ejecutar el Juego

```bash
# En Windows
python App.py

# En macOS/Linux
python3 App.py
```

### 🎮 Solución de Problemas de Instalación

**Error: "ModuleNotFoundError: No module named 'pygame'"**
```bash
pip install --upgrade pygame
```

**Error: "No module named 'pygame.mixer'"**
```bash
pip uninstall pygame
pip install pygame --no-cache-dir
```

**El juego va lento:**
- Reduce la calidad gráfica en Opciones
- Cierra otras aplicaciones
- Actualiza drivers de GPU

---

## 🕹️ Guía de Juego

### 🎮 Controles Básicos

| Acción | Control |
|--------|---------|
| Seleccionar letra | Clic izquierdo en letra |
| Borrar última letra | Botón "BORRAR" |
| Enviar respuesta | Botón "ENVIAR" |
| Usar power-up | Clic en el power-up |
| Navegar menús | Clic en botones |
| Cambiar volumen | Deslizador en Opciones |

### 📖 Cómo Jugar

1. **Menú Principal:** Elige entre Jugar, Ver Logros, Tienda, Opciones o Salir
2. **Seleccionar Mundo:** Elige un mundo desbloqueado (mínimo 1-5)
3. **Seleccionar Nivel:** Elige un nivel disponible del mundo
4. **Resolver Pregunta:** 
   - Lee la pregunta en pantalla
   - Se muestra el alfabeto completo (las letras que no están en la respuesta aparecen atenuadas)
   - Selecciona letras para formar la respuesta
   - ¡Cuidado con el tiempo!
5. **Enviar Respuesta:** Haz clic en "ENVIAR" cuando termines
6. **Recompensas:** Obtén puntos, monedas y experiencia

### 🎯 Objetivos

- ✅ Completar todos los niveles
- 🏆 Desbloquear todos los logros
- 💰 Acumular 5000 monedas (Logro Millonario)
- 👑 Alcanzar nivel 50 (Logro Leyenda)
- 🔮 Descubrir los logros secretos

### ⚡ Sistema de Power-ups

| Power-up | Costo | Efecto | Descuento |
|----------|-------|--------|-----------|
| 🔍 Pista | 100💰 | Revela una letra correcta | - |
| ⏱️ Tiempo | 150💰 | Agrega 30 segundos | - |
| ✨ Letra | 200💰 | Aparecen 2 letras extra | - |
| ⚡ Saltear | 500💰 | Completa el nivel automáticamente | - |
| ❤️ Vida | 300💰 | Agrega 1 vida (máx 5) | - |
| 🎁 Caja Misteriosa | 1000💰 | Premio aleatorio sorpresa | - |

### 📊 Sistema de Recompensas

```
Base:           Puntos del nivel
+ Tiempo:       Segundos restantes × 2
+ Racha:        Respuestas correctas seguidas × 10
+ Perfecto:     100 puntos (sin errores)
= TOTAL:        Puntos a ganar

Monedas:        Total puntos ÷ 10
Experiencia:    Total puntos ÷ 5
```

### 🔥 Racha y Bonificaciones

- **Racha 5+:** +10% recompensa
- **Racha 10+:** +25% recompensa
- **Racha 20+:** +50% recompensa

---

## 🌍 Contenido del Juego

### Mundo 1: 🌍 El Amanecer Digital
**Tema:** Los orígenes de la tecnología moderna
- **Jefe Final:** Alan Turing
- **Niveles:** 5
- **Dificultad:** 1-2
- **Recompensa:** 100-200 puntos

**Ejemplo de pregunta:** "Lenguaje de programación creado por Guido van Rossum" → **PYTHON**

### Mundo 2: 🎨 El Renacimiento Artístico
**Tema:** Grandes obras maestras y sus creadores
- **Jefe Final:** Leonardo da Vinci
- **Niveles:** 3
- **Dificultad:** 2-3
- **Recompensa:** 200-250 puntos
- **Requisito:** Completar Mundo 1

### Mundo 3: 🔬 La Revolución Científica
**Tema:** Descubrimientos que cambiaron el mundo
- **Jefe Final:** Albert Einstein
- **Niveles:** 2
- **Dificultad:** 3-4
- **Recompensa:** 300 puntos
- **Requisito:** Completar Mundo 2

### Mundo 4: ⚡ El Poder de la Energía (SECRETO)
**Tema:** Energía y poder no convencional
- **Jefe Final:** Nikola Tesla
- **Niveles:** 1
- **Dificultad:** 4
- **Recompensa:** 500 puntos
- **Requisito:** 1000 monedas + Completar Mundo 3

### Mundo 5: 👽 Misterios del Cosmos (ÉPICO)
**Tema:** Lo desconocido y lo inexplicable
- **Jefe Final:** ??? (Misterio)
- **Niveles:** 1
- **Dificultad:** 5 (Máximo)
- **Recompensa:** 1000 puntos
- **Requisito:** Completar TODOS los mundos

---

## 🏆 Sistema de Logros

### Logros Normales (Visibles)

| Logro | Descripción | Recompensa | Dificultad |
|-------|-------------|-----------|-----------|
| 🌟 Primer Paso | Completa tu primer nivel | 100💰 | Fácil |
| 📚 Coleccionista | Completa 10 niveles | 500💰 | Media |
| 🏆 Maestro Supremo | Completa todos los niveles | 2000💰 | Épica |
| ⚡ Veloz | Completa un nivel en < 30s | 300💰 | Media |
| 💯 Perfecto | Completa sin errores | 400💰 | Difícil |
| 🔥 Racha de 10 | 10 respuestas correctas seguidas | 600💰 | Difícil |
| 🗺️ Explorador | Descubre todos los mundos | 800💰 | Épica |
| 💰 Millonario | Acumula 5000 monedas | 1000💰 | Épica |
| 👑 Leyenda | Alcanza el nivel 50 | 1500💰 | Legendaria |

### Logros Secretos (Ocultos)

| Logro | Descripción | Recompensa |
|-------|-------------|-----------|
| 🔮 Misterio Antiguo | ??? | 999💰 |
| 🎮 Gamer Pro | ??? | 2000💰 |

---

## 👑 Sistema de Progresión

### Niveles de Jugador

```
Nivel 1  → Nivel 2     : 100 EXP requerida
Nivel 2  → Nivel 3     : 150 EXP requerida
Nivel 3  → Nivel 4     : 225 EXP requerida
...
Cada nivel requiere: EXP actual × 1.5
```

### Beneficios por Nivel

- **Nivel 1-10:** +1% recompensa acumulativa
- **Nivel 11-20:** +2% recompensa acumulativa
- **Nivel 21-30:** +3% recompensa acumulativa
- **Nivel 31-40:** +5% recompensa acumulativa
- **Nivel 41-50:** +10% recompensa acumulativa
- **Nivel 50+:** Desbloqueado Mundo 5 (si completaste otros)

---

## ⚙️ Configuración

### Pantalla

| Opción | Efecto |
|--------|--------|
| **Pantalla Completa** | Toglea modo fullscreen |
| **Calidad Gráfica** | Baja/Media/Alta (afecta FPS) |
| **VSync** | Sincronización vertical |
| **FPS Límite** | Máximo 60 FPS (optimizado) |

### Audio

| Opción | Rango | Default |
|--------|-------|---------|
| **Volumen Música** | 0-100% | 70% |
| **Volumen Efectos** | 0-100% | 80% |
| **Música Activada** | On/Off | On |
| **Efectos Activados** | On/Off | On |

### Juego

| Opción | Default |
|--------|---------|
| **Idioma** | Español |
| **Controles** | Mouse |
| **Notificaciones** | Activadas |
| **Animaciones** | Activadas |
| **Antialiasing** | Activado |

---

## 📂 Estructura del Proyecto

```
Crucigrama/
├── App.py                              # Archivo principal (2295 líneas)
├── config_worldcross.json              # Configuración del juego
├── save_worldcross.json                # Progreso guardado del jugador
├── progreso_worldcross.json            # Historial de progreso
│
├── assets/
│   ├── Musica/
│   │   ├── Musica-De-Fondo.wav        # Música principal
│   │   ├── correcto.wav                # Sonido de letra correcta
│   │   ├── incorrecto.wav              # Sonido de error
│   │   ├── ganador.wav                 # Sonido de victoria
│   │   ├── perdedor.wav                # Sonido de derrota
│   │   ├── mundo_completo.wav          # Sonido de mundo completado
│   │   └── intro.wav                   # Sonido de introducción
│   │
│   └── Style/
│       ├── Montserrat-SemiBold.ttf    # Fuente principal
│       ├── Montserrat-Light.ttf        # Fuente clara
│       └── Montserrat-Bold.ttf         # Fuente negrita
│
└── docs/
    ├── README.md                       # Este archivo
    ├── RESUMEN_EJECUTIVO.md           # Resumen del análisis
    ├── ANALISIS_BUGS_Y_ISSUES.md      # Bugs identificados
    ├── MEJORAS_PROPUESTAS.md          # Mejoras sugeridas
    ├── DOCUMENTACION_TECNICA.md       # Documentación técnica
    └── GUIA_DESARROLLO.md             # Guía para desarrolladores
```

---

## 🐛 Troubleshooting

### El juego no inicia

**Problema:** `ModuleNotFoundError: No module named 'pygame'`

**Solución:**
```bash
pip install pygame
# O si usas Python 3 específicamente:
pip3 install pygame
```

### El juego se ve pixelado o pequeño

**Problema:** La ventana no se redimensiona correctamente

**Solución:**
1. Abre Opciones (⚙️)
2. Desactiva "Pantalla Completa"
3. Arrastra los bordes de la ventana para redimensionar

### No hay sonido

**Problema:** Los archivos de audio faltan o no se cargan

**Solución:**
1. Verifica que la carpeta `assets/Musica/` existe
2. Verifica que los archivos .wav están en la carpeta
3. Abre Opciones y ajusta el volumen
4. Restablece la configuración eliminando `config_worldcross.json`

### El juego se congela o va lento

**Problema:** Rendimiento bajo en máquinas antiguas

**Soluciones:**
1. Cierra otras aplicaciones
2. En Opciones, reduce la Calidad Gráfica a "Baja"
3. Desactiva Animaciones en Opciones
4. Desactiva VSync

### Las letras no se seleccionan

**Problema:** Los clics no se registran

**Solución:**
1. Asegúrate de hacer clic exactamente en el círculo de la letra
2. Intenta hacer doble clic
3. Reinicia el juego

### El guardado no funciona

**Problema:** No se guarda el progreso

**Solución:**
1. Verifica permisos de carpeta (lectura/escritura)
2. Elimina `save_worldcross.json` para resetear
3. Ejecuta como administrador (si es necesario)

---

## 📚 Documentación Técnica

### Para Jugadores
- **README.md** ← Estás aquí
- [RESUMEN_EJECUTIVO.md](docs/RESUMEN_EJECUTIVO.md) - Overview del proyecto

### Para Desarrolladores
- [DOCUMENTACION_TECNICA.md](docs/DOCUMENTACION_TECNICA.md) - Arquitectura detallada
- [GUIA_DESARROLLO.md](docs/GUIA_DESARROLLO.md) - Cómo extender el juego
- [ANALISIS_BUGS_Y_ISSUES.md](docs/ANALISIS_BUGS_Y_ISSUES.md) - Bugs conocidos
- [MEJORAS_PROPUESTAS.md](docs/MEJORAS_PROPUESTAS.md) - Mejoras futuras

---

## 🚀 Características Planeadas (v3.0)

Estas son las mejoras de mayor impacto que consideramos valiosas:

- [ ] Multiplayer local (2 jugadores)
- [ ] Desafíos diarios (Daily Challenges)
- [ ] Ranking online para comparar puntuaciones
- [ ] Editor de niveles para crear contenido propio

*(Los demás puntos quedan en documentación interna para no saturar el README)*

---

## 🎓 Aprende Jugando

**WORLD CROSS** es educativo. Mientras juegas:

- 🔬 Aprenderás sobre **Ciencia e Historia**
- 🎨 Descubrirás **Grandes Artistas y Obras**
- 💻 Explorarás **Historia de la Tecnología**
- 📚 Expandirás tu **Vocabulario**
- 🧠 Ejercitarás tu **Memoria y Deducción**

---


## 💻 Requisitos Técnicos

```python
Python 3.8+
pygame 2.x
json (built-in)
random (built-in)
time (built-in)
math (built-in)
os (built-in)
sys (built-in)
datetime (built-in)
```

---


---

## 🤝 Contribuir

Si encontraste un bug o tienes una sugerencia:

1. Abre una **Issue** describiendo el problema
2. Incluye pasos para reproducir
3. Adjunta screenshot si es relevante
4. Sugiere una corrección si tienes una

---

## 📜 Licencia

Este proyecto está bajo la licencia **MIT**. Eres libre de:

- ✅ Usar el juego personal y comercialmente
- ✅ Modificar el código
- ✅ Distribuir copias
- ✅ Usar con fines educativos

Con la condición de mantener la atribución original.

---

## 👨‍💻 Autor

**Desarrollador:** ALEJANDRO MENDIETA  
**Versión:** 2.0 - EDICIÓN DELUXE  
**Fecha:** Marzo 2026  
**Estado:** Production Ready ✅

---

## 🙏 Agradecimientos

- `Pygame` - Por la excelente librería de juegos
- `Montserrat` - Por las fuentes utilizadas
- Los jugadores por el feedback y soporte

---

## 📞 Soporte

### Contacto

Para reportar problemas o sugerencias:
- 📧 Email: [Tu email aquí]
- 🐛 GitHub Issues: [URL del repositorio]
- 💬 Discord: [Tu servidor Discord]

### Reportar Bug

```
Describe el problema:
Pasos para reproducir:
Resultado esperado:
Resultado actual:
Sistema operativo:
Versión de Python:
```

---

## 🎉 Comienza a Jugar

1. **Instala:** `pip install pygame`
2. **Ejecuta:** `python App.py`
3. **Disfruta:** ¡Haz clic en Jugar!

### Consejos para Comenzar

- 💡 Lee las pistas cuidadosamente
- ⏱️ Administra bien el tiempo
- 💰 Guarda monedas para power-ups
- 🎯 Intenta completar sin errores (Logro Perfecto)
- 🔮 Descubre los logros secretos

---

## 📈 Progresión Típica

```
Sesión 1:   Mundo 1 completo (30-45 min)
Sesión 2:   Mundos 2-3 completos (1 hora)
Sesión 3:   Mundo 4 (secreto) (45 min)
Sesión 4:   Mundo 5 épico + logros (1-2 horas)
Total:      ~4-5 horas de juego entretenido
```

---

<div align="center">

### 🌟 ¡Disfruta jugando WORLD CROSS! 🌟

*"El legado de las palabras te espera..."*

[![Python](https://img.shields.io/badge/Made%20with-Python%203.8%2B-blue?logo=python&logoColor=white)](https://www.python.org/)
[![Pygame](https://img.shields.io/badge/Powered%20by-Pygame%202.x-green?logo=pygame&logoColor=white)](https://www.pygame.org/)

**Version 2.0 - EDICIÓN DELUXE**

Última actualización: Marzo 4, 2026

</div>

---

## 📋 Changelog

### v2.0 - EDICIÓN DELUXE
- ✨ 4 bugs críticos solucionados
- 📚 Documentación exhaustiva (2300+ líneas)
- 🎮 Sistema de juego balanceado y pulido
- 🏆 11 logros implementados
- 💾 Sistema de guardado automático funcionando
- 🎨 Gráficos mejorados y optimizados

### v1.0 - Lanzamiento Inicial
- 🎮 5 mundos temáticos
- 📍 15+ niveles
- 🏆 Sistema de logros
- 💰 Sistema de monedas
- ⚡ 4 power-ups

---

**¿Listo para comenzar tu aventura?** Ejecuta `python App.py` y ¡que comience el juego! 🎮✨
