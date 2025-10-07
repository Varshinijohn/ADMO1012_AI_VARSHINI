import pandas as pd
from sklearn.tree import DecisionTreeClassifier, plot_tree
import matplotlib.pyplot as plt

# Sample data
data = {'Age': [22, 25, 47, 52],
        'Experience': [1, 3, 10, 23],
        'Rank': [1, 2, 3, 4],
        'Nationality': ['UK', 'USA', 'USA', 'UK'],
        'Go': ['YES', 'NO', 'YES', 'NO']}

df = pd.DataFrame(data)
df['Nationality'] = df['Nationality'].map({'UK': 0, 'USA': 1})
df['Go'] = df['Go'].map({'YES': 1, 'NO': 0})

features = ['Age', 'Experience', 'Rank', 'Nationality']
X = df[features]
y = df['Go']

dtree = DecisionTreeClassifier()
dtree = dtree.fit(X, y)

plt.figure(figsize=(10,6))
plot_tree(dtree, feature_names=features, filled=True)
plt.show()
