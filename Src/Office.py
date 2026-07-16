import math
import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt

def comprimir_Office():

    df = pd.read_csv("Data/tij_InVS.dat", sep = r"\s+", header=None, names= ["tiempo", "persona1", "persona2"])

    # print(df.head())

    # print("Cantidad de filas y columnas =", df.shape)

    # print("nombres de columnas = ", df.columns)

    # print(df.info())

    #esto de aqui acomoda en orden horizontralmente poniendo a los nodos mas pequeños en laisquieray los grandes en la derecha

    df["nodo 1"] = df[["persona1", "persona2"]].min(axis=1)
    df["nodo 2"] = df[["persona1", "persona2"]].max(axis=1)

    print(df.head(20), "\n")

    grupos  = df.groupby(["nodo 1", "nodo 2"]).size().reset_index(name="cantidad_interacciones")

    print(grupos.head(20))

    grupos.to_csv(path_or_buf= "Data/Oficina.txt", sep= " ", header = True , index= False)

comprimir_Office()


def red_oficina():
    
    df = pd.read_csv(
        "Data/Oficina.txt", sep = ' ', header= None,
        names=["i", "j"]
    )

    
    G = nx.from_pandas_edgelist(df, source = "i", target = "j", create_using=nx.Graph() ) 


    #saca el grupo de componentes connectados mas largo
    comp_conex_maxima = max(nx.connected_components(G), key = len )
    numeroccm = len(comp_conex_maxima)

    print("\n # de grupo de comppnentes connectados más largo = " , numeroccm)

    pos = nx.forceatlas2_layout(G, pos=None, max_iter=100, jitter_tolerance=1.0, scaling_ratio=20, gravity=1,seed = 42)

    plt.figure(figsize = (10,10))

    nodes = G.nodes()
    degree  = G.degree()
    
    size = [5*degree[n] for n in nodes]
    
    nx.draw(G, pos = pos,  node_size= size, cmap=plt.cm.viridis, node_color=range(len(G)), edge_color='grey', width= 0.2)
    
    plt.savefig("Data/Office.png", dpi=150, bbox_inches="tight")

    plt.close()

