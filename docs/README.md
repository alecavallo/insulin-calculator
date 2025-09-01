# Documentación del Proyecto Insulin Calculator

Esta carpeta contiene toda la documentación del proyecto de procesamiento de datos de insulina.

## Estructura de la Documentación

### 📋 Archivos Principales

- **`README.md`** - Este archivo, guía general de la documentación
- **`api.md`** - Documentación de la API y módulos del proyecto
- **`data_schema.md`** - Esquema y estructura de los datos de MiniMed
- **`user_guide.md`** - Guía de usuario para el proyecto

### 📊 Documentación de Datos

- **Esquemas de datos**: Definición de columnas y tipos de datos
- **Ejemplos de uso**: Casos de uso comunes y ejemplos prácticos
- **Validaciones**: Reglas de validación de datos

### 🔧 Documentación Técnica

- **Arquitectura**: Diseño del sistema y flujo de datos
- **Configuración**: Guías de configuración del proyecto
- **Despliegue**: Instrucciones de instalación y despliegue

## Cómo Contribuir a la Documentación

1. **Mantener actualizada**: La documentación debe reflejar el estado actual del código
2. **Usar ejemplos**: Incluir ejemplos prácticos siempre que sea posible
3. **Formato consistente**: Seguir el formato Markdown establecido
4. **Revisión**: Revisar la documentación antes de hacer commits

## Convenciones de Documentación

### Estructura de Archivos Markdown

```markdown
# Título Principal

## Descripción
Breve descripción del contenido.

## Secciones
- Usar encabezados H2 (##) para secciones principales
- Usar encabezados H3 (###) para subsecciones
- Usar listas para enumerar elementos

## Código
```python
# Ejemplos de código con sintaxis highlighting
def ejemplo():
    return "código de ejemplo"
```

## Enlaces
- [Enlaces internos](ruta/relativa)
- [Enlaces externos](https://ejemplo.com)
```

### Emojis para Organización

- 📋 **Guías**: Documentación de usuario y tutoriales
- 🔧 **Técnico**: Documentación de desarrollo y API
- 📊 **Datos**: Esquemas y estructura de datos
- 🚀 **Despliegue**: Configuración y despliegue
- 🐛 **Troubleshooting**: Solución de problemas

## Herramientas de Documentación

### Generación Automática

El proyecto puede generar documentación automáticamente usando:

```bash
# Generar documentación de API
python -m pydoc -w src/

# Generar documentación con Sphinx (futuro)
sphinx-build -b html docs/source docs/build/html
```

### Validación de Enlaces

```bash
# Verificar enlaces rotos en la documentación
markdown-link-check docs/*.md
```

## Mantenimiento

### Checklist de Revisión

- [ ] Documentación actualizada con cambios en el código
- [ ] Ejemplos funcionan correctamente
- [ ] Enlaces internos y externos funcionan
- [ ] Formato consistente en todos los archivos
- [ ] Información clara y comprensible

### Frecuencia de Actualización

- **Documentación de API**: Actualizar con cada cambio en la API
- **Guías de usuario**: Revisar mensualmente
- **Esquemas de datos**: Actualizar cuando cambien los datos de entrada
- **README principal**: Mantener siempre actualizado

## Recursos Adicionales

- [Markdown Guide](https://www.markdownguide.org/)
- [GitHub Flavored Markdown](https://github.github.com/gfm/)
- [Python Documentation](https://docs.python.org/3/)
- [Pandas Documentation](https://pandas.pydata.org/docs/)

