import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


data = { 
    "student name" : ["Misba" , "Anjum" , "bebo" , "chinnu" , "twinkle" , "pinky" , "chinky", "rinky" , "mahesh" , "gopal"],
    "age" : [12, 13, 14, 15, 16, 17, 18, 19, 20 , 21],
    "gender": ['F', 'F', 'F', 'M', 'F', 'F', 'F', 'F', 'M','M'],
    "department": ["BCA","BBA","BCOM","MCA","MBA","MSC","BSC","MCOM","BTECH","MTECH"],
    "grade": ["A","B","C","A","B","C","A","B","C","A"],
    "maths": [98,97,86,85,74,63,52,51,28,45],
    "english": [88,36,74,43,53,75,84,63,76,43],
    "physics": [96,35,48,63,71,88,93,33,44,54],
    "attendance %": [95,23,42,88,67,56,47,34,29,73 ]
}

students_df = pd.DataFrame(data)
print(students_df)


try:
    students_df.to_csv("students_data.csv",index=False)
    print("file saved succesfully")
except Exception as e:
    print("error while saving file :" , e)

students_df = pd.read_csv("students_data.csv")
print("file loaded successfully")

students_df["total marks"] = students_df["maths"] + students_df["english"]+ students_df["physics"]
students_df["average marks"] = students_df["total marks"] / 3

def students_grade(avg):
    if avg >= 85:
        return "A"
    elif avg >= 70:
        return "B"
    elif avg >= 55:
        return "c"
    else:
        return "fail"
    
students_df["grade"] = students_df["average marks"].apply(students_grade)
students_df.head()

print("stduents who scored A grade : \n")
for name,grade in zip(students_df["student name"],students_df["grade"]):
    if grade == "A":
        print(name)

avg_array = np.array(students_df["average marks"])  

print("class average:" , np.mean(avg_array))
print("highest marks:", np.max(avg_array))
print("lowest marks:", np.min(avg_array))

plt.figure(figsize=(8,5))
sns.barplot(x="department",y="average marks",data=students_df,estimator=np.mean)
plt.title("average marks by department")
plt.show()

plt.figure(figsize=(8,5))
sns.scatterplot(x="attendance %", y = "average marks", hue ="department",data=students_df)
plt.title("attendance vs performance")
plt.show()

subject_avg = students_df[["maths","english","physics"]].mean()

plt.figure(figsize=(8,5))

plt.plot(subject_avg.index,subject_avg.values, marker ='o',linestyle='--',color='black')
plt.title("average marks in each subject")
plt.xlabel("subject")
plt.ylabel("average marks")
plt.grid(True)
plt.show()

top5 = students_df.sort_values(by="total marks", ascending = False).head()

plt.figure(figsize=(8,5))
sns.barplot(x="student name", y="total marks", data=top5)
plt.title("top 5 students by total marks")
plt.show()

students_df["gender"].value_counts().plot(kind="pie",autopct="%1.1f%%",figsize=(6,6))
plt.title("gender distribution")
plt.ylabel("")
plt.show()

