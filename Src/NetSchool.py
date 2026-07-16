import math
import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt

def leer_netschool():
    df = pd.read_csv(
        "Data/NetSchool.txt", sep = '\t', header= None,
        names=["i", "j", "weight"]
    )

    
    G = nx.from_pandas_edgelist(df, source = "i", target = "j", create_using=nx.Graph() ) 


    #saca el nodo que tiene más conexiones e indica cuantas son)
    comp_conex_maxima = max(nx.connected_components(G), key = len )
    len(comp_conex_maxima)

    pos = nx.forceatlas2_layout(G, pos=None, max_iter=100, jitter_tolerance=1.0, scaling_ratio=20, gravity=0.0001, 
                       distributed_action=False, strong_gravity=False, node_mass=None, node_size=None, 
                       weight=None, linlog=False, seed= 42, dim=2, store_pos_as=None)

    plt.figure(figsize = (10,10))

    nodes = G.nodes()
    degree  = G.degree()
    
    size = [0.1*degree[n] for n in nodes]
    
    nx.draw(G,pos = pos, node_size = size, cmap = plt.cm.viridis, node_color=range(len(G)), edge_color="black", width = 0.001)
    
    plt.savefig("Data/NetSchool.png", dpi=150, bbox_inches="tight")
  
    plt.close()


