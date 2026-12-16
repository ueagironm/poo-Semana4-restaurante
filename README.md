# Tarea Semana 4: Organización Modular en Python (Sistema de Restaurante)

**Estudiante:** Girón Mera Richard Jackson  
**Asignatura:** Programación Orientada a Objetos — Universidad Estatal Amazónica (UEA)

## Descripción del sistema desarrollado

Sistema básico de gestión para un restaurante implementado en Python bajo el paradigma de Programación Orientada a Objetos. Permite registrar platos o bebidas (`Producto`), clientes atendidos (`Cliente`) y administrarlos desde un servicio central (`Restaurante`) aplicando constructores `__init__()`, métodos propios y el método especial `__str__()`.

## Estructura del proyecto

```text
restaurante_app/
├── modelos/
│   ├── producto.py      # Define la clase Producto (nombre, categoría, precio)
│   └── cliente.py       # Define la clase Cliente (nombre, teléfono, mesa)
├── servicios/
│   └── restaurante.py   # Define la clase Restaurante para gestionar productos y clientes
└── main.py              # Punto de entrada: importa los módulos, crea objetos y ejecuta el sistema
```

## Reflexión sobre la modularización y separación de responsabilidades

Modularizar el proyecto separando `modelos`, `servicios` y `main.py` evita concentrar todo el código en un solo archivo difícil de leer. Al darle a cada módulo una responsabilidad única —los modelos solo representan datos y comportamientos de cada entidad, el servicio coordina las listas de registros y `main.py` únicamente inicia la ejecución—, el código resulta más ordenado, fácil de mantener y sencillo de ampliar en el futuro sin romper otras partes del programa.

## Ejecución

```bash
cd restaurante_app
python main.py
```