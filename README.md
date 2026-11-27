
# Actividad 4 - Mobile Testing

## Objetivo

Desarrollar un método que permita mostrar un listado simple de productos y realizar dos pruebas unitarias para validar su funcionamiento.

## Desarrollo

El proyecto fue desarrollado en Python.

Se creó una lista de productos con la siguiente información:

- ID
- Nombre
- Descripción
- Precio
- Moneda
- Disponibilidad en stock

Se implementó el método `display_products()`, que recibe una lista de productos y devuelve la información preparada para mostrarse.

## Pruebas unitarias

Se realizaron dos pruebas unitarias:

### Test 1: Lista con productos

Se valida que, cuando se recibe una lista con productos, la información pueda mostrarse correctamente.

### Test 2: Lista vacía

Se valida que, cuando el listado está vacío, no se devuelva información para mostrar.

## Ejecución de las pruebas

Para ejecutar las pruebas unitarias desde la terminal, utilizar el siguiente comando:

```bash
python -m unittest discover -s tests -v
```

## Resultado

Las dos pruebas unitarias se ejecutaron correctamente.
