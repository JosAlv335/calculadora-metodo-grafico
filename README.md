# Graficadora - Backend Django + Frontend React

Proyecto de graficadora con backend en Django y frontend en React.

## Requisitos previos

- Python 3.8+ (para backend)
- Node.js 14+ (para frontend)
- Git

## Instalación

### 1. Clonar el repositorio

```bash
git clone https://github.com/JosAlv335/calculadora-metodo-grafico.git
cd Graficadora
```

### 2. Configurar Backend (Django)

```bash
# Crear entorno virtual
python -m venv venv

# Activar entorno virtual
# En Windows (PowerShell):
.\venv\Scripts\Activate.ps1

# En Windows (CMD):
venv\Scripts\activate.bat

# En Linux/Mac:
source venv/bin/activate

# Instalar dependencias
pip install -r backend/requirements.txt

# Aplicar migraciones
cd backend
python manage.py migrate

# Crear superusuario (opcional)
python manage.py createsuperuser

# Ejecutar servidor
python manage.py runserver
```

El backend estará disponible en: `http://localhost:8000`

### 3. Configurar Frontend (React)

```bash
# En una nueva terminal, desde la raíz del proyecto
cd frontend

# Instalar dependencias
npm install

# Ejecutar servidor de desarrollo
npm start
```

El frontend estará disponible en: `http://localhost:3000`

## Estructura del Proyecto

```
Graficadora/
├── backend/                 # Django backend
│   ├── manage.py
│   ├── db.sqlite3
│   ├── backend/            # Configuración principal
│   └── solver/             # App principal
│
├── frontend/               # React frontend
│   ├── public/
│   ├── src/
│   │   ├── App.js
│   │   ├── index.js
│   │   └── ...
│   ├── package.json
│   └── ...
│
└── README.md
```

## Scripts útiles

### Backend

```bash
# Crear nuevas migraciones
python manage.py makemigrations

# Aplicar migraciones
python manage.py migrate

# Acceder a la shell interactiva
python manage.py shell

# Ejecutar tests
python manage.py test
```

### Frontend

```bash
# Build para producción
npm run build

# Ejecutar tests
npm test

# Limpiar node_modules (si hay problemas)
rm -r node_modules
npm install
```

## Variables de entorno

Crear un archivo `.env` en la raíz de cada carpeta si es necesario:

### Backend: `backend/.env`
```
DEBUG=True
SECRET_KEY=your-secret-key-here
ALLOWED_HOSTS=localhost,127.0.0.1
```

### Frontend: `frontend/.env`
```
REACT_APP_API_URL=http://localhost:8000/api
```

## Despliegue

### En producción

Para desplegar a producción, consulta la documentación de:
- [Django Deployment](https://docs.djangoproject.com/en/stable/howto/deployment/)
- [React Deployment](https://create-react-app.dev/docs/deployment/)

## Solución de problemas

### Error: "venv no existe"
```bash
python -m venv venv
```

### Error: "node_modules no existe"
```bash
cd frontend
npm install
```

### Puerto 8000/3000 en uso
```bash
# Django en otro puerto
python manage.py runserver 8001

# React en otro puerto
PORT=3001 npm start
```

## Licencia

[Especifica tu licencia aquí]

## Autor

[Tu nombre o equipo]
