Sistema de Getion de Compras por Periodo

Sistema Registro de Compra en intervalos de periodo.

Configuración Manual

Crear y Activar Entorno Virtual
Crear entorno virtual
python -m venv env

Activar entorno virtual (Windows)
env\Scripts\activate

Activar entorno virtual (Linux/Mac)
source env/bin/activate

Instalar Dependencias
pip install -r requirements.text

Migraciones
python manage.py makemigrations
python manage.py migrate

ProyectoFinal/
├── ProyectoFinal/          # Configuración principal del proyecto Django
├── qwen3/                  # App para evaluación de variables contables con Qwen3
├── store/                  # App para gestión de almacenamiento y datos
├── venv/                   # Entorno virtual de Python
├── env.dev                 # Variables de entorno para desarrollo
├── db.sqlite3              # Base de datos SQLite (desarrollo)
├── manage.py               # Script principal de administración de Django
├── requirements.txt        # Dependencias del proyecto
└── README.MD               # Documentación completa del proyecto y API

API Endpoints

Views cliente
- `GET /cliente/` - Lista de clientes
- `POST /cliente/` - Crear un nuevo clientes 
- `GET /cliente/{id}/` - Trae un cliente especifico
- `PUT /cliente/{id}/` - Actualiza un cliente
- `DELETE /cliente/{id}/` - Borra un cliente

Views Membresía
- `GET /membresia/` - Lista de membresías
- `POST /membresia/` - Crear una nueva membresía
- `GET /membresia/{id}/` - Trae una membresía específica
- `PUT /membresia/{id}/` - Actualiza una membresía
- `DELETE /membresia/{id}/` - Borra una membresía

Views Periodo
- `GET /periodo/` - Lista de periodos
- `POST /periodo/` - Crear un nuevo periodo
- `GET /periodo/{id}/` - Trae un periodo específico
- `PUT /periodo/{id}/` - Actualiza un periodo
- `DELETE /periodo/{id}/` - Borra un periodo

Views Nivel
- `GET /nivel/` - Lista de niveles
- `POST /nivel/` - Crear un nuevo nivel
- `GET /nivel/{id}/` - Trae un nivel específico
- `PUT /nivel/{id}/` - Actualiza un nivel
- `DELETE /nivel/{id}/` - Borra un nivel

Views Detalle
- `GET /detalle/` - Lista de detalles
- `POST /detalle/` - Crear un nuevo detalle
- `GET /detalle/{id}/` - Trae un detalle específico
- `PUT /detalle/{id}/` - Actualiza un detalle
- `DELETE /detalle/{id}/` - Borra un detalle

Views Marca
- `GET /marca/` - Lista de marcas
- `POST /marca/` - Crear una nueva marca
- `GET /marca/{id}/` - Trae una marca específica
- `PUT /marca/{id}/` - Actualiza una marca
- `DELETE /marca/{id}/` - Borra una marca

Views Tipo
- `GET /tipo/` - Lista de tipos
- `POST /tipo/` - Crear un nuevo tipo
- `GET /tipo/{id}/` - Trae un tipo específico
- `PUT /tipo/{id}/` - Actualiza un tipo
- `DELETE /tipo/{id}/` - Borra un tipo

Views Tienda
- `GET /tienda/` - Lista de tiendas
- `POST /tienda/` - Crear una nueva tienda
- `GET /tienda/{id}/` - Trae una tienda específica
- `PUT /tienda/{id}/` - Actualiza una tienda
- `DELETE /tienda/{id}/` - Borra una tienda


## 📁 Estructura del Proyecto

```

```

## 📊 Datos de Ejemplo

El proyecto incluye datos de ejemplo en `fixtures/accounting_data.json`:

### Contabilidad Mensual (2024)
- **12 registros** de enero a diciembre
- Ingresos mensuales: $45,000 - $75,000
- Egresos mensuales: $32,000 - $60,000
- Saldo mensual: $13,000 - $18,000
- Capital acumulado: $200,000 - $362,000

### Contabilidad Anual
- **3 registros** (2022, 2023, 2024)
- Ingresos anuales: $650,000 - $750,000
- Egresos anuales: $480,000 - $550,000
- Saldo anual: $170,000 - $200,000

### Tipos de Cambio Bolívares
- **12 registros** de enero a diciembre 2024
- Tasa BCV: $36.50 - $51.20
- Tasa promedio: $36.25 - $50.90
- Tasa Binance: $36.80 - $51.70
- Tasa Airtm: $36.00 - $50.20

### Cargar Datos de Ejemplo
```bash
# Usar el script automático
python load_data.py

# O cargar manualmente
python manage.py loaddata fixtures/accounting_data.json
```

## 🔧 Configuración de Variables de Entorno

### Archivo .env
```env
# DeepSeek API Configuration
DEEPSEEK_API_KEY=tu_api_key_aqui
DEEPSEEK_API_URL=https://api.deepseek.com/v1/chat/completions

# Django Configuration
DEBUG=True
SECRET_KEY=tu_secret_key_aqui
ALLOWED_HOSTS=localhost,127.0.0.1

# Database Configuration
DATABASE_URL=sqlite:///db.sqlite3
```

## 🌐 Endpoints de la API

### Base URL: `http://localhost:8000/api/evaluacion/`

#### 1. Consulta Directa a DeepSeek
```bash
POST /deepseek/direct/
```

#### 2. Consulta con Contexto
```bash
POST /deepseek/context/
```

#### 3. Consulta con Datos Contables
```bash
POST /deepseek/accounting/
```

#### 4. Gestión de Datos Contables
```bash
GET /accounting/monthly/     # Datos mensuales
GET /accounting/annual/      # Datos anuales
GET /accounting/exchange_rates/  # Tipos de cambio
GET /accounting/aggregation/ # Datos agregados
```

## 📊 Modelos de Datos

### Contabilidad Mensual
- `fecha`: Fecha del registro
- `ingresos`: Ingresos del mes
- `egresos`: Egresos del mes
- `saldo`: Saldo del mes
- `capital`: Capital del mes
- `mes`: Nombre del mes

### Contabilidad Anual
- `year`: Año del registro
- `ingresos`: Ingresos del año
- `egresos`: Egresos del año
- `saldo`: Saldo del año
- `capital`: Capital del año

### Tipos de Cambio
- `fecha`: Fecha del tipo de cambio
- `tasa_bcv`: Tasa del Banco Central
- `tasa_promedio`: Tasa promedio
- `tasa_binance`: Tasa de Binance
- `tasa_airtm`: Tasa de Airtm

## 🔍 Ejemplos de Uso

### Consulta Simple
```bash
curl -X POST http://localhost:8000/api/evaluacion/deepseek/direct/ \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "¿Cuál es la capital de Francia?",
    "max_tokens": 100
  }'
```

### Análisis Financiero
```bash
curl -X POST http://localhost:8000/api/evaluacion/deepseek/accounting/ \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "Analiza nuestro rendimiento financiero",
    "include_accounting": true,
    "accounting_type": "both"
  }'
```

## 🛠️ Comandos Útiles

### Gestión del Entorno Virtual
```bash
# Desactivar entorno virtual
deactivate

# Eliminar entorno virtual
rm -rf env  # Linux/Mac
rmdir /s env  # Windows
```

### Gestión de Django
```bash
# Crear migraciones específicas
python manage.py makemigrations evaluacion_variables

# Aplicar migraciones específicas
python manage.py migrate evaluacion_variables

# Validar configuración
python manage.py check

# Acceder al shell de Django
python manage.py shell
```

### Gestión de Variables de Entorno
```bash
# Verificar variables cargadas
python -c "from dotenv import load_dotenv; load_dotenv(); import os; print(os.getenv('DEEPSEEK_API_KEY'))"
```

## 🔐 Seguridad

- Las claves API se almacenan en variables de entorno
- El archivo `.env` debe estar en `.gitignore`
- Usar HTTPS en producción
- Configurar `ALLOWED_HOSTS` apropiadamente

## 📝 Notas Importantes

- Todas las marcas de tiempo están en UTC
- El uso de tokens se rastrea para cada solicitud
- El tiempo de procesamiento se mide en segundos
- La API incluye seguimiento de IP y user agent
- Los montos financieros usan DecimalField para precisión

## 🆘 Solución de Problemas

### Error de Migraciones
```bash
python manage.py makemigrations --empty evaluacion_variables
python manage.py migrate
```

### Error de Dependencias
```bash
pip install --upgrade pip
pip install -r requirements.text --force-reinstall
```

### Error de Variables de Entorno
```bash
# Verificar que el archivo .env existe
ls -la .env

# Verificar contenido
cat .env
```

## 📞 Soporte

Para más información, consulta la documentación completa en `API_DOCUMENTATION.md`.

## 🏗️ Arquitectura

El sistema está diseñado con:
- **Django 5.2.7**: Framework web principal
- **Django REST Framework**: API REST
- **SQLite**: Base de datos por defecto
- **python-dotenv**: Gestión de variables de entorno
- **DeepSeek-R1**: Modelo de IA para consultas

## 🔄 Flujo de Datos

1. **Solicitud** → API Endpoint
2. **Validación** → Serializers
3. **Procesamiento** → Views
4. **Integración** → DeepSeek API
5. **Almacenamiento** → Base de Datos
6. **Respuesta** → JSON Response
