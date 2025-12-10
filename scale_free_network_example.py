"""
Ejemplo de Red Scale-Free usando el modelo de Barabási-Albert

Este script genera una red scale-free con 1000 nodos y visualiza:
1. La estructura de la red
2. La distribución de grados (conexiones) en escala log-log
"""

import networkx as nx
import matplotlib.pyplot as plt
import numpy as np
from collections import Counter


def generate_barabasi_albert_network(n=1000, m=3):
    """
    Genera una red scale-free usando el modelo de Barabási-Albert.

    Parámetros:
    -----------
    n : int
        Número de nodos en la red (default: 1000)
    m : int
        Número de aristas a adjuntar desde un nuevo nodo a nodos existentes
        (default: 3)

    Retorna:
    --------
    G : networkx.Graph
        Red scale-free generada
    """
    G = nx.barabasi_albert_graph(n, m)
    return G


def plot_network(G, sample_size=200):
    """
    Visualiza la red (muestra una subred para mejor visualización).

    Parámetros:
    -----------
    G : networkx.Graph
        Red a visualizar
    sample_size : int
        Número de nodos a mostrar (para evitar sobrecarga visual)
    """
    # Para redes grandes, mostramos solo una muestra
    if len(G) > sample_size:
        nodes = list(G.nodes())[:sample_size]
        G_sample = G.subgraph(nodes)
    else:
        G_sample = G

    plt.figure(figsize=(12, 10))

    # Calculamos el grado de cada nodo para colorear según su importancia
    degrees = dict(G_sample.degree())
    node_colors = [degrees[node] for node in G_sample.nodes()]

    # Layout spring para mejor visualización
    pos = nx.spring_layout(G_sample, k=0.5, iterations=50, seed=42)

    # Dibujamos la red
    nx.draw_networkx_nodes(G_sample, pos,
                          node_color=node_colors,
                          node_size=100,
                          cmap=plt.cm.plasma,
                          alpha=0.7)

    nx.draw_networkx_edges(G_sample, pos,
                          alpha=0.2,
                          width=0.5)

    plt.title(f'Red Scale-Free (Barabási-Albert)\nMuestra de {len(G_sample)} nodos de {len(G)} totales',
              fontsize=14, fontweight='bold')
    plt.axis('off')

    # Agregar colorbar
    sm = plt.cm.ScalarMappable(cmap=plt.cm.plasma,
                               norm=plt.Normalize(vmin=min(node_colors),
                                                 vmax=max(node_colors)))
    sm.set_array([])
    cbar = plt.colorbar(sm, ax=plt.gca(), fraction=0.046, pad=0.04)
    cbar.set_label('Grado del nodo', rotation=270, labelpad=20)

    plt.tight_layout()
    return plt.gcf()


def plot_degree_distribution(G):
    """
    Visualiza la distribución de grados en escala log-log.

    Parámetros:
    -----------
    G : networkx.Graph
        Red a analizar
    """
    # Obtener los grados de todos los nodos
    degrees = [G.degree(n) for n in G.nodes()]

    # Contar la frecuencia de cada grado
    degree_count = Counter(degrees)
    deg, cnt = zip(*sorted(degree_count.items()))

    # Crear figura con dos subplots
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))

    # Plot 1: Distribución en escala normal
    ax1.bar(deg, cnt, width=0.8, color='skyblue', edgecolor='navy', alpha=0.7)
    ax1.set_xlabel('Grado (k)', fontsize=12, fontweight='bold')
    ax1.set_ylabel('Frecuencia', fontsize=12, fontweight='bold')
    ax1.set_title('Distribución de Grados\n(Escala Normal)', fontsize=14, fontweight='bold')
    ax1.grid(True, alpha=0.3)

    # Plot 2: Distribución en escala log-log (característica de redes scale-free)
    ax2.scatter(deg, cnt, s=50, alpha=0.6, color='red', edgecolors='darkred')
    ax2.set_xscale('log')
    ax2.set_yscale('log')
    ax2.set_xlabel('Grado (k) [escala log]', fontsize=12, fontweight='bold')
    ax2.set_ylabel('Frecuencia [escala log]', fontsize=12, fontweight='bold')
    ax2.set_title('Distribución de Grados\n(Escala Log-Log)', fontsize=14, fontweight='bold')
    ax2.grid(True, alpha=0.3, which="both", ls="-", linewidth=0.5)

    # Añadir línea de tendencia en log-log
    if len(deg) > 1:
        # Calcular la pendiente (exponente gamma)
        log_deg = np.log10(deg)
        log_cnt = np.log10(cnt)
        coeffs = np.polyfit(log_deg, log_cnt, 1)
        poly = np.poly1d(coeffs)

        ax2.plot(deg, 10**poly(log_deg), 'g--', linewidth=2,
                label=f'Ajuste: P(k) ~ k^{coeffs[0]:.2f}')
        ax2.legend(fontsize=11)

    plt.tight_layout()
    return fig


def print_network_statistics(G):
    """
    Imprime estadísticas relevantes de la red.

    Parámetros:
    -----------
    G : networkx.Graph
        Red a analizar
    """
    degrees = [G.degree(n) for n in G.nodes()]

    print("\n" + "="*60)
    print("ESTADÍSTICAS DE LA RED SCALE-FREE")
    print("="*60)
    print(f"Número de nodos: {G.number_of_nodes()}")
    print(f"Número de aristas: {G.number_of_edges()}")
    print(f"\nGrado promedio: {np.mean(degrees):.2f}")
    print(f"Grado mínimo: {np.min(degrees)}")
    print(f"Grado máximo: {np.max(degrees)}")
    print(f"Mediana del grado: {np.median(degrees):.2f}")
    print(f"Desviación estándar: {np.std(degrees):.2f}")

    # Encontrar los nodos hub (nodos con mayor grado)
    degree_dict = dict(G.degree())
    hubs = sorted(degree_dict.items(), key=lambda x: x[1], reverse=True)[:5]

    print(f"\nTop 5 nodos 'hub' (mayor conectividad):")
    for node, degree in hubs:
        print(f"  Nodo {node}: {degree} conexiones")

    # Coeficiente de clustering
    avg_clustering = nx.average_clustering(G)
    print(f"\nCoeficiente de clustering promedio: {avg_clustering:.4f}")

    # Componentes conectados
    num_components = nx.number_connected_components(G)
    print(f"Número de componentes conectados: {num_components}")

    print("="*60 + "\n")


def main():
    """
    Función principal que ejecuta el ejemplo completo.
    """
    print("\n🌐 Generando red scale-free con el modelo de Barabási-Albert...")

    # Parámetros de la red
    n_nodes = 1000  # Número de nodos
    m_edges = 3     # Número de aristas a adjuntar desde cada nuevo nodo

    # Generar la red
    G = generate_barabasi_albert_network(n=n_nodes, m=m_edges)

    # Imprimir estadísticas
    print_network_statistics(G)

    # Visualizar la red
    print("📊 Generando visualización de la red...")
    fig1 = plot_network(G, sample_size=200)
    plt.savefig('barabasi_albert_network.png', dpi=300, bbox_inches='tight')
    print("✅ Visualización de la red guardada como 'barabasi_albert_network.png'")

    # Visualizar distribución de grados
    print("📈 Generando gráfica de distribución de grados...")
    fig2 = plot_degree_distribution(G)
    plt.savefig('degree_distribution.png', dpi=300, bbox_inches='tight')
    print("✅ Distribución de grados guardada como 'degree_distribution.png'")

    # Mostrar las gráficas
    plt.show()

    print("\n✨ ¡Proceso completado exitosamente!")
    print("\nNota: En una red scale-free, la distribución de grados sigue una")
    print("ley de potencia P(k) ~ k^(-γ), visible como una línea recta en")
    print("la gráfica log-log. Esto significa que hay pocos nodos con muchas")
    print("conexiones ('hubs') y muchos nodos con pocas conexiones.")


if __name__ == "__main__":
    main()
