# Ejemplo de Red Scale-Free (Barabási-Albert)

Este ejemplo demuestra cómo generar y visualizar una red scale-free usando el modelo de Barabási-Albert con Python.

## 🔬 ¿Qué es una Red Scale-Free?

Una red scale-free (libre de escala) es una red cuya distribución de grados sigue una ley de potencia, al menos asintóticamente. Esto significa que:

- **Pocos nodos tienen muchas conexiones** (nodos "hub")
- **Muchos nodos tienen pocas conexiones**
- La distribución sigue: P(k) ~ k^(-γ)

## 📋 Requisitos

Instala las dependencias necesarias:

```bash
pip install networkx matplotlib numpy
```

## 🚀 Cómo Ejecutar

Ejecuta el script principal:

```bash
python scale_free_network_example.py
```

## 📊 Salidas Generadas

El script genera:

1. **barabasi_albert_network.png**: Visualización de la red (muestra de 200 nodos)
2. **degree_distribution.png**: Distribución de grados en escala normal y log-log
3. **Estadísticas en consola**: Métricas clave de la red

## 🔍 Características del Modelo Barabási-Albert

El modelo se basa en dos principios:

1. **Crecimiento**: La red crece continuamente mediante la adición de nuevos nodos
2. **Adhesión preferencial**: Los nuevos nodos se conectan preferentemente a nodos que ya tienen muchas conexiones

### Parámetros del Modelo

- **n**: Número total de nodos (default: 1000)
- **m**: Número de aristas que cada nuevo nodo crea al unirse a la red (default: 3)

## 📈 Interpretación de Resultados

### Gráfica de la Red
- Los nodos están coloreados según su grado (número de conexiones)
- Colores más cálidos indican nodos con mayor conectividad (hubs)

### Distribución de Grados

**Escala Normal**: Muestra que pocos nodos tienen muchas conexiones

**Escala Log-Log**: Debe mostrar aproximadamente una línea recta, confirmando el comportamiento scale-free con:
- P(k) ~ k^(-γ)
- El exponente γ típicamente está entre 2 y 3

## 🌐 Aplicaciones Reales

Las redes scale-free aparecen en muchos sistemas reales:

- **Internet**: Routers y servidores
- **Redes sociales**: Conexiones entre personas
- **Redes biológicas**: Interacciones de proteínas
- **Citaciones científicas**: Referencias entre artículos
- **Red eléctrica**: Distribución de energía

## 🔧 Personalización

Puedes modificar los parámetros en la función `main()`:

```python
# Cambiar el número de nodos
G = generate_barabasi_albert_network(n=2000, m=5)
```

## 📚 Referencias

- Barabási, A.-L., & Albert, R. (1999). "Emergence of scaling in random networks". *Science*, 286(5439), 509-512.
- Newman, M. E. J. (2003). "The structure and function of complex networks". *SIAM Review*, 45(2), 167-256.
