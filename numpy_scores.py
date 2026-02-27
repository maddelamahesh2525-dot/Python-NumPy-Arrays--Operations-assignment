np.random.seed(42)

# Task 01
scores = np.random.randint(50, 101, size=(5, 4))
print("Original Scores:")
print(scores)
print()

print("3rd student in 2nd subject:")
print(scores[2, 1])
print()

print("Last 2 students:")
print(scores[3:5, :])
print()

print("First 3 students in subjects 2 and 3:")
print(scores[0:3, 1:3])
print()


# Task 02
col_means = np.mean(scores, axis=0)
col_means_rounded = np.round(col_means, 2)
print("Column-wise mean:")
print(col_means_rounded)
print()

curve = np.array([5, 3, 7, 2])
curved_scores = scores + curve

curved_scores = np.where(curved_scores > 100, 100, curved_scores)
print("Curved scores:")
print(curved_scores)
print()

row_max = np.max(curved_scores, axis=1)
print("Row-wise max:")
print(row_max)
print()


# Task 03
row_mins = np.min(curved_scores, axis=1, keepdims=True)
row_maxs = np.max(curved_scores, axis=1, keepdims=True)

normalized_scores = (curved_scores - row_mins) / (row_maxs - row_mins)
print("Normalized scores:")
print(normalized_scores)
print()

highest_val = np.max(normalized_scores)

location = np.where(normalized_scores == highest_val)
student_index = location[0][0]
subject_index = location[1][0]

print("Index of highest value:")
print("Student index:", student_index)
print("Subject index:", subject_index)
print()

mask = curved_scores > 90
above_90 = curved_scores[mask]
print("Scores strictly above 90:")
print(above_90)
