import numpy as np 
import matplotlib.pyplot as plt 
from scipy.cluster.hierarchy import dendrogram , linkage
from sklearn.cluster import AgglomerativeClustering
X = np.array([[1,2],[2,1],[4,5],[5,4],[8,9]])

plt.figure(figsize = (8,5))

linked = linkage(X, method ="ward")

dendrogram(linked, orientation = 'top', distance_sort = 'descending', show_leaf_counts =True)
plt.title("Hierarchical Cluster ")
plt.show()