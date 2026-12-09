from sklearn.tree import DecisionTreeClassifier

hours = [[1], [2], [3], [4], [5], [6], [7], [8]]   # 2D: one row per sample
results = [0, 0, 0, 1, 1, 1, 1, 1]                 # 1D labels are fine

model = DecisionTreeClassifier()
model.fit(hours, results)

print(model.predict([[2], [5]]))   # -> [0 1]
