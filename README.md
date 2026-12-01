# Examen Programación Web — Flask

**Autor:** Bernardo Aguirre D. — IPLACEX, Técnico en Informática (2026)

Aplicación web en Python con Flask que tiene un menú principal con dos botones. Cada botón abre un formulario:

- **Ejercicio 1 — Cálculo de compras:** recibe nombre, edad y cantidad de tarros de pintura ($9.000 c/u). Aplica 15 % de descuento entre 18 y 30 años (inclusive), 25 % a mayores de 30 y 0 % a menores de 18. Muestra el nombre, el total sin descuento, el descuento y el total a pagar.
- **Ejercicio 2 — Inicio de sesión:** valida los usuarios registrados `juan` / `admin` (administrador) y `pepe` / `user` (usuario), y muestra el mensaje de bienvenida o "Usuario o contraseña incorrectos".

## Estructura

```
Bernardo_Aguirre_Examen_Flask/
├── main.py                # rutas y lógica en Python
├── requirements.txt
├── static/
│   └── css/
│       └── estilos.css    # estilos de todas las páginas
└── templates/
    ├── base.html          # plantilla base
    ├── index.html         # menú principal
    ├── ejercicio1.html    # formulario de compras
    └── ejercicio2.html    # formulario de inicio de sesión
```

## Ejecución

```bash
python -m venv venv
venv\Scripts\activate        # Windows
pip install -r requirements.txt
python main.py
```

Luego abrir http://127.0.0.1:5000 en el navegador.
