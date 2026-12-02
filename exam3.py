import numpy as np
import matplotlib.pyplot as plt

year = list(range(2000, 2015)) 

grade_8 = [7.4, 5.5, 5.1, 4.5, 4.4, 4.0, 4.0, 3.0, 3.1, 2.7, 2.9, 2.4, 1.9, 1.8, 1.4]
grade_10 = [14.0, 12.2, 10.1, 8.9, 8.3, 7.5, 7.6, 7.2, 5.9, 6.3, 6.6, 5.5, 5.0, 4.4, 3.2]
grade_12 = [20.6, 19.0, 16.9, 15.8, 15.6, 13.6, 12.2, 12.3, 11.4, 11.2, 10.7, 10.3, 9.3, 8.5, 6.7]

plt.figure(figsize=(10, 6))
print("Answer A")
plt.plot(year, grade_12, marker='^', color='green', linewidth=2, label='Grade 12')
print("Answer B")
plt.plot(year, grade_8, marker='o', color='blue', linewidth=2, label='Grade 8')
plt.plot(year, grade_10, marker='s', color='orange', linewidth=2, label='Grade 10')

plt.title('Indicators on Children and Youth', fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Year', fontsize=12, labelpad=10)
plt.ylabel('Percentage of Students Who Smoke (%)', fontsize=12, labelpad=10)

plt.xticks(year, rotation=45)
plt.ylim(0, 25)

plt.grid(True, linestyle='--', alpha=0.5)

plt.legend(title="Student Levels", fontsize=11, title_fontsize=12, loc='upper right')

plt.tight_layout()
plt.show()
print("we see grade 12 is highest than grade 10 and 8")
print("ទិន្នន័យមានការធ្លាក់ចុៈដូចគ្នា")
print("Data are not same with mean median maximun minimun")