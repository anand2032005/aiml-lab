from sklearn import datasets
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC
import matplotlib.pyplot as plt

data = datasets.load_digits()

X = data.images.reshape((len(data.images),-1))
y = data.target

sc = StandardScaler()
X_train,X_test,y_train,y_test = train_test_split(X,y,test_size=0.2,random_state=42)
X_train = sc.fit_transform(X_train)
X_test = sc.transform(X_test)

model = SVC(kernel='rbf',gamma=0.001,C=100)
model.fit(X_train,y_train)

pred = model.predict(X_test)

for i, (image,p) in enumerate(zip(X_test[:5],pred[:5])):
    plt.subplot(1,5,i + 1)
    plt.title(f'Predicted: {p}')
    plt.imshow(image.reshape((8,8)),cmap=plt.cm.gray)
    plt.axis('off')
plt.show()