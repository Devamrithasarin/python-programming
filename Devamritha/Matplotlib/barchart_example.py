import matplotlib.pyplot as plt

categories = ["Math", "Science", "English", "History", "Geography"]# x -axis
scores = [97, 92, 95, 98, 96] # y- axis

plt.bar(categories, scores, color = "orange")
plt.xlabel("subjects")
plt.ylabel("scores")
plt.title("exams scores by subjects")
plt.grid()
plt.show()