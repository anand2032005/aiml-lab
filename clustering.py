from sklearn.cluster import KMeans,AgglomerativeClustering,DBSCAN
from sklearn import datasets
import matplotlib.pyplot as plt

blobs,_ = datasets.make_blobs(n_samples=300,centers=5,random_state=42)
moons,_ = datasets.make_moons(n_samples=300,noise=0.05,random_state=42)

kmeans = KMeans(n_clusters=4,random_state=42)
agglomerative = AgglomerativeClustering(n_clusters=4)
dbscan = DBSCAN(eps=0.3, min_samples=5)

kmeans_moons = kmeans.fit_predict(moons)
agglomerative_moons = agglomerative.fit_predict(moons)
dbscan_moons = dbscan.fit_predict(moons)

kmeans_blobs = kmeans.fit_predict(blobs)
agglomerative_blobs = agglomerative.fit_predict(blobs)
dbscan_blobs = dbscan.fit_predict(blobs)

fig,ax = plt.subplots(3,2,figsize=(12,6))

ax[0,0].scatter(blobs[:,0],blobs[:,1],c=kmeans_blobs,cmap='viridis')
ax[1,0].scatter(blobs[:,0],blobs[:,1],c=agglomerative_blobs,cmap='viridis')
ax[2,0].scatter(blobs[:,0],blobs[:,1],c=dbscan_blobs,cmap='viridis')

ax[0,1].scatter(moons[:,0],moons[:,1],c=kmeans_moons,cmap='viridis')
ax[1,1].scatter(moons[:,0],moons[:,1],c=agglomerative_moons,cmap='viridis')
ax[2,1].scatter(moons[:,0],moons[:,1],c=dbscan_moons,cmap='viridis')
plt.show()