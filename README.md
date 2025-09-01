# Insulin Calculator

Un proyecto de Python para procesar datos de insulina desde reportes CSV de MiniMed utilizando herramientas de ciencia de datos e inteligencia artificial.

## 🎯 Propósito

Este proyecto está diseñado para extraer, procesar y analizar datos de reportes CSV de dispositivos MiniMed para el manejo de la diabetes. Utiliza técnicas de ciencia de datos y machine learning para proporcionar insights valiosos sobre el manejo de la insulina.

## 🏗️ Estructura del Proyecto

```
insulin-calculator/
├── data/                    # Datos del proyecto
│   ├── raw/                # Datos originales sin procesar
│   ├── processed/          # Datos procesados y limpios
│   ├── interim/            # Datos intermedios
│   └── external/           # Datos externos
├── src/                    # Código fuente
│   ├── data/              # Módulos de carga y procesamiento de datos
│   ├── features/           # Ingeniería de características
│   ├── models/             # Modelos de machine learning
│   ├── visualization/      # Visualizaciones y gráficos
│   └── utils/              # Utilidades y configuraciones
├── notebooks/              # Jupyter notebooks para exploración
├── tests/                  # Tests unitarios y de integración
├── config/                 # Archivos de configuración
├── docs/                   # Documentación del proyecto
├── scripts/                # Scripts de ejecución
└── results/                # Resultados y outputs
    ├── models/             # Modelos entrenados
    ├── plots/              # Gráficos generados
    └── reports/            # Reportes de resultados
```

## 🚀 Instalación

### Requisitos Previos

- Python 3.8 o superior
- pip (gestor de paquetes de Python)

### Instalación del Proyecto

1. **Clonar el repositorio:**
   ```bash
   git clone https://github.com/yourusername/insulin-calculator.git
   cd insulin-calculator
   ```

2. **Crear entorno virtual:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # En Windows: venv\Scripts\activate
   ```

3. **Instalar dependencias:**
   ```bash
   pip install -e .
   ```

4. **Instalar dependencias de desarrollo (opcional):**
   ```bash
   pip install -e ".[dev]"
   ```

5. **Configurar pre-commit hooks:**
   ```bash
   pre-commit install
   ```

## 📊 Uso

### Procesamiento Básico de Datos

```python
from src.data.data_loader import DataLoader

# Inicializar el cargador de datos
loader = DataLoader()

# Listar reportes disponibles
reports = loader.list_available_reports()
print(f"Reportes disponibles: {reports}")

# Cargar un reporte específico
df = loader.load_minimed_report("Franco Cavallo 29-08-25.csv")

# Guardar datos procesados
loader.save_processed_data(df, "processed_data.parquet", format="parquet")
```

### Ejecutar el Pipeline Completo

```bash
# Procesar todos los reportes disponibles
python scripts/run_pipeline.py

# Procesar un reporte específico
python scripts/run_pipeline.py --report "Franco Cavallo 29-08-25.csv"

# Con logging detallado
python scripts/run_pipeline.py --verbose
```

### Exploración de Datos con Jupyter

```bash
# Iniciar Jupyter Notebook
jupyter notebook notebooks/

# O usar Jupyter Lab
jupyter lab notebooks/
```

## 🔧 Configuración

### Variables de Entorno

Copia el archivo de ejemplo y configura tus variables:

```bash
cp env.example .env
```

Edita `.env` con tus configuraciones específicas.

### Configuración del Proyecto

El archivo `config/config.yaml` contiene todas las configuraciones del proyecto:

- Rutas de datos
- Configuración de modelos
- Parámetros de procesamiento
- Configuración de logging

## 🧪 Testing

### Ejecutar Tests

```bash
# Ejecutar todos los tests
pytest

# Con cobertura
pytest --cov=src

# Tests específicos
pytest tests/test_data_loader.py
```

### Calidad de Código

```bash
# Formatear código
black src/ tests/

# Verificar estilo
flake8 src/ tests/

# Verificación de tipos
mypy src/
```

## 📈 Características

### ✅ Implementado

- [x] Carga y procesamiento de datos CSV de MiniMed
- [x] Limpieza automática de datos
- [x] Parsing de fechas y eventos
- [x] Sistema de logging configurable
- [x] Configuración centralizada
- [x] Tests unitarios básicos
- [x] Estructura modular del proyecto

### 🚧 En Desarrollo

- [ ] Ingeniería de características avanzada
- [ ] Modelos de machine learning
- [ ] Visualizaciones interactivas
- [ ] API REST para consultas
- [ ] Dashboard web

### 📋 Planificado

- [ ] Análisis predictivo de dosis de insulina
- [ ] Detección de patrones anómalos
- [ ] Recomendaciones personalizadas
- [ ] Integración con otros dispositivos médicos
- [ ] Reportes automáticos

## 🤝 Contribución

### Guías de Contribución

1. **Fork** el proyecto
2. **Crea** una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. **Commit** tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. **Push** a la rama (`git push origin feature/AmazingFeature`)
5. **Abre** un Pull Request

### Estándares de Código

- Seguir PEP 8 para estilo de código
- Usar type hints en todas las funciones
- Documentar todas las funciones y clases
- Mantener cobertura de tests > 80%
- Usar commits convencionales

## 📄 Licencia

Este proyecto está bajo la Licencia MIT - ver el archivo [LICENSE](LICENSE) para detalles.

## 🆘 Soporte

### Problemas Comunes

**Error de importación de módulos:**
```bash
# Asegúrate de estar en el directorio raíz del proyecto
cd insulin-calculator
export PYTHONPATH="${PYTHONPATH}:$(pwd)/src"
```

**Error de dependencias:**
```bash
# Reinstalar dependencias
pip install -r requirements.txt --force-reinstall
```

### Contacto

- **Issues**: [GitHub Issues](https://github.com/yourusername/insulin-calculator/issues)
- **Email**: your.email@example.com

## 🙏 Agradecimientos

- Equipo de desarrollo de MiniMed por los formatos de datos
- Comunidad de Python por las excelentes herramientas de ciencia de datos
- Contribuidores del proyecto

---

**⚠️ Nota Médica**: Este proyecto es para fines educativos y de investigación. No debe usarse para decisiones médicas sin supervisión profesional.