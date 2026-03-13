
import networkx as nx
import matplotlib.pyplot as plt

#Criar o grafo(mapa da cidade)
G = nx.Graph()

#Adicionar locais e as distâncias
G.add_edge("Restaurante", "Bairro A", weight=2)
G.add_edge("Restaurante", "Bairro B", weight=4)
G.add_edge("Bairro A", "Bairro C", weight=1)
G.add_edge("Bairro B", "Bairro C", weight=2)
G.add_edge("Bairro C", "Bairro D", weight=3)


#Calcular a melhor rota
rota = nx.shortest_path(G, "Restaurante","Bairro D", weight="weight")

print("Melhor rota encontrada:")
print(rota)

#Desenhar o grafo
pos = nx.spring_layout(G)
nx.draw(G, pos, with_labels=True, node_color="lightblue", node_size=2000)

labels = nx.get_edge_attributes(G, "weight")
nx.draw_networkx_edge_labels(G, pos, edge_labels=labels)


plt.title("Mapa de Entregas - Sabor Express")
plt.show



from sklearn.cluster import KMeans
import numpy as np

# Coordenadas de entregas (exemplo)
entregas = np.array([
    [1,2],
    [2,1],
    [3,2],
    [8,8],
    [9,8],
    [8,9]
])

# Criar 2 grupos de entregas
kmeans = KMeans(n_clusters=2)

kmeans.fit(entregas)

print("Grupos de entregas:")
print(kmeans.labels_)