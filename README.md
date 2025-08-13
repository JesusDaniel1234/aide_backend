
---
### **Análisis Inteligente de Datos Empresariales (AIDE)**
---

## 🎯 **Descripción general del proyecto**

**AIDE** es una plataforma web donde un usuario puede:

1. Crear una cuenta y subir sus archivos de datos (como archivos CSV de ventas, gastos o inventario).
2. El sistema analiza esos datos estadísticamente (media, desviación, tendencias, etc.).
3. El sistema presenta esos análisis en gráficas y tablas en el frontend.
4. El usuario puede filtrar datos, ver estadísticas clave, y descargar un reporte.

---

## 🧑‍💻 Público objetivo:

* Dueños de negocios pequeños que no saben programar pero quieren analizar sus datos.
* Estudiantes o consultores que necesitan análisis rápidos sin usar Excel o Python.

---

## 🧱 Tecnologías que vas a usar

| Área          | Herramienta                    |
| ------------- | ------------------------------ |
| Backend       | Django + Django REST Framework |
| Cálculo       | pandas, numpy, scipy           |
| Frontend      | React + Chart.js (o Recharts)  |
| Base de datos | PostgreSQL o SQLite            |
| Autenticación | JWT (SimpleJWT)                |
| Estilo        | Tailwind CSS                   |
| Extras        | Docker (si te animas), Git     |

---

## 🧾 Casos de Uso detallados

### ✅ 1. Registro e inicio de sesión

**Actor**: Usuario
**Descripción**: El usuario se registra con su correo y contraseña, luego inicia sesión.
**Tecnologías**: Django, DRF, SimpleJWT

---

### ✅ 2. Subida de archivo CSV

**Actor**: Usuario autenticado
**Descripción**:

* Usuario elige un archivo CSV (por ejemplo, ventas.csv).
* El sistema valida que el archivo tenga columnas válidas.
* Se guarda en la base de datos el contenido del archivo (si quieres), o simplemente se procesa sin guardar.

**Ejemplo CSV**:

| Fecha      | Producto | Ventas | Costo |
| ---------- | -------- | ------ | ----- |
| 2025-06-01 | A        | 1500   | 900   |
| 2025-06-02 | B        | 1000   | 700   |

---

### ✅ 3. Análisis estadístico automático

**Actor**: Sistema (Django)
**Descripción**:

* Calcula:

  * Total de ventas.
  * Promedio diario de ventas.
  * Producto más vendido.
  * Desviación estándar del ingreso.
* Retorna los datos al frontend como JSON.

**Ejemplo respuesta JSON**:

```json
{
  "total_ventas": 2500,
  "promedio_ventas": 1250,
  "producto_mas_vendido": "A",
  "desviacion_ventas": 250
}
```

---

### ✅ 4. Visualización de datos

**Actor**: Usuario
**Descripción**:

* React usa los datos del backend para mostrar:

  * Gráfica de líneas: Ventas por día.
  * Gráfica de barras: Ventas por producto.
  * Tabla con resumen estadístico.

**Librería**: Recharts (muy amigable)

---

### ✅ 5. Generación de Reporte

**Actor**: Usuario
**Descripción**:

* Al hacer clic en “Descargar Reporte”, el backend genera un PDF con:

  * Las gráficas.
  * Los valores estadísticos.
  * Una pequeña conclusión.

**Herramienta**: WeasyPrint o ReportLab en Django.

---

## 🧪 Ejemplo de flujo completo (Usuario)

1. Se registra e inicia sesión.
2. Sube un archivo CSV con datos de ventas.
3. El sistema analiza y muestra:

   * **Gráfica de ventas por día**.
   * **Tabla con productos más vendidos**.
   * **Indicadores**: promedio, total, máximos.
4. El usuario filtra los datos por fechas.
5. Finalmente, genera un reporte en PDF.

---

## 🗂️ Estructura de carpetas (simplificada)

```
/aide-backend
│
├── manage.py
├── /aide
│   ├── settings.py
│   └── urls.py
├── /api
│   ├── models.py         ← Modelo para datasets
│   ├── serializers.py    ← Serializadores DRF
│   ├── views.py          ← Views con lógica de cálculo
│   ├── urls.py
│   └── analysis.py       ← Cálculos estadísticos con pandas
│
└── /media                ← Archivos CSV subidos

/aide-frontend
│
├── /src
│   ├── App.jsx
│   ├── /components
│   │   └── Charts.jsx
│   ├── /pages
│   │   ├── Login.jsx
│   │   ├── Upload.jsx
│   │   └── Dashboard.jsx
│   └── /services
│       └── api.js        ← Fetch al backend
```

---

## 📌 ¿Qué aprenderás con este proyecto?

* Cómo conectar Django y React (API REST).
* Cómo hacer cálculos estadísticos automáticos con pandas.
* Cómo renderizar datos en gráficas interactivas.
* Cómo manejar autenticación con JWT.
* Cómo estructurar un proyecto real, con buenas prácticas.

---
