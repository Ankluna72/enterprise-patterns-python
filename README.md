# Patrones de Diseño Empresarial en Python: Repository & Unit of Work 🐍🏗️

Este proyecto es una demostración práctica de dos de los patrones de diseño arquitectónico empresarial más importantes del catálogo de Martin Fowler: **Repository** (Repositorio) y **Unit of Work** (Unidad de Trabajo). 

El proyecto simula el backend de un sistema de comercio electrónico (e-commerce) en donde podemos realizar pedidos, afectando el inventario de los productos de manera transaccional.

## 🧠 ¿Qué son estos patrones?

### Patrón Repository (Repositorio)
El Repositorio actúa como un intermediario entre la lógica de dominio de nuestra aplicación y la capa de persistencia de datos. Nos permite acceder a los objetos de nuestra base de datos utilizando una interfaz similar a una colección en memoria (`.add()`, `.get()`, `.list()`). Esto significa que nuestra lógica de negocio no tiene por qué saber si estamos usando SQLite, PostgreSQL, o simplemente una lista de prueba.

### Patrón Unit of Work (Unidad de Trabajo)
La Unidad de Trabajo mantiene una lista de los objetos afectados por una transacción de negocio y coordina que los cambios se escriban de forma segura y consistente. Asegura que todas las operaciones dentro de la transacción (como crear una orden y reducir el stock) se ejecuten correctamente de principio a fin, o fallen y se deshagan (rollback) en conjunto. No deja lugar a estados parciales o corrupciones de datos.

## 🛒 Caso de Uso: E-Commerce

Imagina que un cliente realiza un pedido:
1. Se crea un nuevo `Order` (Pedido).
2. Se descuenta el `stock` de cada `Product` (Producto) comprado.

Si un producto no tiene stock suficiente o la base de datos falla durante la transacción, gracias a nuestra **Unit of Work**, todo el pedido se cancela automáticamente sin descontar el stock parcialmente.

## 🗂️ Estructura del Proyecto

```text
enterprise-patterns-python/
│
├── models.py                    # Modelos de dominio (Order, Product, OrderItem)
├── unit_of_work.py              # Clase abstracta UoW + Implementación SQLite
├── repositories/
│   ├── base.py                  # Interfaz abstracta AbstractRepository[T]
│   ├── order_repository.py      # Implementación SqliteOrderRepository
│   └── product_repository.py    # Implementación SqliteProductRepository
├── services/
│   └── order_service.py         # Lógica de negocio (OrderService)
├── tests/
│   └── test_order_service.py    # Pruebas unitarias con Pytest
├── main.py                      # Script de demostración interactivo
└── requirements.txt             # Dependencias del proyecto
```

## 🚀 Cómo ejecutar la demostración

Puedes correr el script `main.py` para ver el sistema en acción. El script llenará una base de datos SQLite de prueba con algunos productos, procesará un pedido exitoso y también simulará un pedido fallido para demostrar cómo el Unit of Work deshace los cambios (rollback) y protege la integridad del stock.

```bash
python main.py
```

## ✅ Ejecución de pruebas

El mayor beneficio de esta arquitectura es su facilidad para ser probada sin depender de una base de datos en producción. Puedes ejecutar las pruebas usando `pytest`:

```bash
pip install -r requirements.txt
pytest
```

---

*Desarrollado y estructurado por **Jefferson Rosas Chambilla***
