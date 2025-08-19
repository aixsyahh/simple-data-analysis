import pandas as pd

# Baca data dari file CSV
data = pd.read_csv('student_scores.csv')

# Hitung rata-rata, max, dan min
average_score = data['Score'].mean()
max_score = data['Score'].max()
min_score = data['Score'].min()

# Cari nama siswa dengan nilai tertinggi dan terendah
max_scorer = data.loc[data['Score'] == max_score, 'Name'].values[0]
min_scorer = data.loc[data['Score'] == min_score, 'Name'].values[0]

# Tampilkan hasil
print(f"Average score: {average_score:.2f}")
print(f"Highest score: {max_score} (Student: {max_scorer})")
print(f"Lowest score: {min_score} (Student: {min_scorer})")
