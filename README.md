# ⚽ Football Player API

API desarrollada con **FastAPI** que obtiene información de jugadores de fútbol mediante **scraping automático de Wikipedia**, almacenamiento local y búsqueda inteligente.

El objetivo del proyecto no era únicamente devolver datos de jugadores, sino construir una arquitectura backend real basada en servicios, persistencia y procesamiento de datos.

---


## 🚀 Características

✅ Búsqueda de jugadores mediante API REST

✅ Scraping automático desde Wikipedia

✅ Persistencia local con SQLite

✅ Arquitectura modular basada en servicios

✅ Normalización inteligente de nombres

✅ Resolución de alias

✅ Evita consultas repetidas gracias a almacenamiento local

✅ Documentación automática con Swagger

✅ Validación automática con Pydantic

---

## 🎯 Ejemplo de uso

Petición:

```http
GET /players/messi
```

El usuario puede escribir:

```txt
messi
MESSI
Lionel Messi
cristiano ronaldo
mbappe
```

Internamente el sistema normaliza la entrada:

```txt
messi

↓

normalización

↓

resolver alias

↓

Lionel_Messi

↓

Wikipedia

↓

SQLite

↓

respuesta JSON
```

Respuesta:

```json
{
    "id":1,
    "name":"Lionel Messi",
    "nationality":"Argentina",
    "birth_date":"24 June 1987",
    "teams":"Inter Miami",
    "position":"Forward"
}
```

---

# 🏗 Arquitectura

El proyecto sigue una separación de responsabilidades inspirada en aplicaciones backend reales:

```txt
Usuario

↓

FastAPI Router

↓

Player Service

↓

Scraper Service

↓

Wikipedia

↓

SQLite
```

Estructura:

```txt
football-player-api/

app/
│
├── database/
├── models/
├── routers/
├── schemas/
├── services/
├── utils/
│
└── main.py
```

### Responsabilidades

**routers/**

Gestión de endpoints.

**services/**

Lógica principal de negocio.

**models/**

Definición de tablas SQLAlchemy.

**schemas/**

Validación y serialización mediante Pydantic.

**utils/**

Funciones auxiliares y normalización.

---

## ⚙️ Stack tecnológico

### Backend

* FastAPI
* Uvicorn

### Base de datos

* SQLite
* SQLAlchemy ORM

### Scraping

* Requests
* BeautifulSoup
* lxml

### Validación

* Pydantic

---

## 🔍 Funcionamiento interno

Cuando se realiza una petición:

```txt
GET /players/messi
```

La API sigue este flujo:

```txt
1. Buscar jugador en SQLite

2. Si existe:
      devolver resultado

3. Si no existe:

      ↓

   Scraping Wikipedia

      ↓

   Extraer información

      ↓

   Guardar en BD

      ↓

   Responder
```

Este enfoque reduce llamadas repetidas y mejora la velocidad en búsquedas posteriores.

---

## 🧠 Implementaciones interesantes

### Normalización de nombres

La API acepta distintas formas de entrada:

```txt
MESSI
messi
Lionel Messi
Mbappé
mbappe
```

Internamente:

* convierte a minúsculas
* elimina espacios innecesarios
* elimina acentos
* resuelve aliases

Esto permite una experiencia más natural para el usuario.

### Persistencia inteligente

Una vez obtenido un jugador:

```txt
Wikipedia → SQLite
```

Las siguientes consultas evitan scraping innecesario.

### Prevención de duplicados

El sistema evita insertar jugadores repetidos comprobando previamente la existencia en la base de datos.

---

## 📚 Documentación automática

FastAPI genera documentación interactiva automáticamente:

```txt
http://127.0.0.1:8000/docs
```

Permite:

* probar endpoints
* visualizar respuestas
* inspeccionar schemas
* realizar pruebas rápidas

---

## 💻 Instalación

Clonar repositorio:

```bash
git clone https://github.com/MitoNacho/football-player-api.git
```

Entrar:

```bash
cd football-player-api
```

Crear entorno virtual:

```bash
python -m venv venv
```

Activar:

Windows:

```bash
venv\Scripts\activate
```

Instalar dependencias:

```bash
pip install -r requirements.txt
```

Ejecutar:

```bash
uvicorn app.main:app --reload
```

Abrir:

```txt
http://127.0.0.1:8000/docs
```

---

## 📖 Aprendizajes

Este proyecto permitió trabajar conceptos habituales en backend moderno:

* APIs REST
* SQLAlchemy ORM
* arquitectura por capas
* scraping web
* persistencia
* validación de datos
* limpieza y transformación de texto
* separación de responsabilidades
* debugging y resolución de errores reales

---

Desarrollado por Nacho Naves 🚀
