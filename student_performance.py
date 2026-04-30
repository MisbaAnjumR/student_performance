import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


data = { 
    "student name" : ["Aarav Sharma","Diya Patel","Rohan Verma","Sneha Reddy","Kabir Singh","Ananya Gupta","Rahul Das","Meera Nair","Arjun Kapoor","Pooja Joshi"],
    "age" : [20, 19, 21, 20, 22, 19, 21, 20, 22, 19],
    "gender": ["Male","Female","Male","Female","Male","Female","Male","Female","Male","Female"],
    "department": ["Computer Science","Electronics","Mechanical","Arts","Civil","Biotechnology","Electrical","Chemical","Commerce","Pharmacy"],
    "grade": [ "A","B","C","A+","D","B+","B","A+","C","B+"],
    "maths": [98,97,86,85,74,63,52,51,28,45],
    "english": [88,36,74,43,53,75,84,63,76,43],
    "physics": [96,35,48,63,71,88,93,33,44,54],
    "attendance %": [92, 85, 78, 95, 68, 88, 80, 97, 74, 90]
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

