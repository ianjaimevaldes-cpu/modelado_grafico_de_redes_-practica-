import math
import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt

def leer_Hospital():
    df = pd.read_csv(
        "Data/Hospital.txt", sep = ' ', header= None,
        names=["i", "j"]
    )

    
    G = nx.from_pandas_edgelist(df, source = "i", target = "j", create_using=nx.Graph() ) 


    #saca el nodo que tiene más conexiones e indica cuantas son)
    comp_conex_maxima = max(nx.connected_components(G), key = len )
    len(comp_conex_maxima)

    plt.figure(figsize = (10,10))

    nodes = G.nodes()
    degree  = G.degree()
    
    size = [5*degree[n] for n in nodes]
    
    nx.draw(G, node_size = size, cmap=plt.cm.viridis, node_color=range(len(G)), edge_color="grey", width = 0.1)
    

    plt.savefig("Data/Hospital.png", dpi=150, bbox_inches="tight")
   
    plt.close()

   

