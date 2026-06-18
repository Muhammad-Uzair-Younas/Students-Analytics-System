import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# loads data from CSV
def load_data():
    return pd.read_csv('studentsInfo.csv',dtype={'Student ID':str})

# Grades assigning module
def assign_grade(row):
    if row['ENG Marks'] < 40 or row['OOP Marks'] < 40 or row['DBMS Marks'] < 40:
        return "Fail"
    if row['Percentage'] >= 80:
        return 'A'
    elif row['Percentage'] >= 60:
        return 'B'
    elif row['Percentage'] >= 40:
        return 'C'
    else:
        return 'Fail'

# Add Students in CSV 
def add_student():    
    sid = st.text_input("Student ID")
    name = st.text_input("Student Name")
    cls = st.text_input("Class")
    eng = st.number_input("English Marks",min_value=0,max_value=100)
    oop = st.number_input("OOP Marks",min_value=0,max_value=100)
    dbms = st.number_input("DBMS Marks",min_value=0,max_value=100)
    if st.button("Add Student"):
        df = load_data()
        if sid in df["Student ID"].values:
            st.error("Student ID already exists")
        elif sid == "" or name == "" or cls == "":
            st.error("Fields cannot be empty")
        else:
            new_student = pd.DataFrame({
                "Student ID": [sid],
                "Name": [name],
                "Class": [cls],
                "ENG Marks": [eng],
                "OOP Marks": [oop],
                "DBMS Marks": [dbms]
            })
            new_student.to_csv("studentsInfo.csv",mode="a",header=False,index=False)
            st.success("Student Added Successfully")

# Updates Marks
def update_marks():    
    st.header("Update Student Marks")
    student_id = st.text_input("Student ID")
    subject = st.selectbox("Select Subject",["ENG Marks", "OOP Marks", "DBMS Marks"])
    marks = st.number_input("New Marks",min_value=0,max_value=100)
    if st.button("Update Marks"):
        df = load_data()
        if student_id not in df["Student ID"].values:
            st.error("Student not found")
        else:
            df.loc[df["Student ID"] == student_id,subject] = marks
            df.to_csv("studentsInfo.csv",index=False)
            st.success("Marks Updated Successfully")

# Deletes student by ID
def delete_student():
    st.header("Delete Student Record")
    student_id = st.text_input("Student ID")
    if st.button("Delete Student"):
        df = load_data()
        if student_id not in df["Student ID"].values:
            st.error("Student not found")
        else:
            df = df[df["Student ID"] != student_id]
            df.to_csv("studentsInfo.csv",index=False)
            st.success("Student Deleted Successfully")

# Calculates Performance (Marks, Average, Percentage)
def performance_calculation():
    st.header("Student Performance")
    sid = st.text_input("Enter Student ID")
    if st.button("Calculate Performance"):
        df = load_data()
        student = df[df["Student ID"] == sid]
        if student.empty:
            st.error("Student Not Found")
        else:
            obtained = student[["ENG Marks", "OOP Marks", "DBMS Marks"]].sum(axis=1).iloc[0]
            average = student[["ENG Marks", "OOP Marks", "DBMS Marks"]].mean(axis=1).iloc[0]
            percentage = (obtained / 300) * 100
            row = {
                "ENG Marks": student["ENG Marks"].iloc[0],
                "OOP Marks": student["OOP Marks"].iloc[0],
                "DBMS Marks": student["DBMS Marks"].iloc[0],
                "Percentage": percentage
            }
            grade = assign_grade(row)
            st.success("Performance Calculated")
            st.write("### Student Details")
            st.write("Name:", student["Name"].iloc[0])
            st.write("Total Marks:", obtained)
            st.write("Average:", round(average, 2))
            st.write("Percentage:", round(percentage, 2))
            st.write("Grade:", grade)

# Calculates Average of each class
def class_wise_average():
    df = load_data()
    df["Total"] = df[["ENG Marks", "OOP Marks", "DBMS Marks"]].sum(axis=1)
    result = (df.groupby("Class")["Total"].mean().reset_index())
    st.dataframe(result)
    fig, ax = plt.subplots()
    ax.bar(result["Class"],result["Total"])
    ax.set_title("Class-wise Average Performance")
    ax.set_xlabel("Class")
    ax.set_ylabel("Average Marks")
    st.pyplot(fig)

# Calcualtes average of each subject
def subject_wise_avg():    
    df = load_data()
    subject_avg = pd.DataFrame({
        "Subject": ["English", "OOP", "DBMS"],
        "Average": [df["ENG Marks"].mean(),df["OOP Marks"].mean(),df["DBMS Marks"].mean()]
    })
    st.dataframe(subject_avg)
    fig, ax = plt.subplots()
    ax.bar(subject_avg["Subject"],subject_avg["Average"])
    ax.set_title("Subject-wise Average")
    ax.set_ylabel("Average Marks")
    st.pyplot(fig)

# Top 3 perdorming students
def topper_students():    
    df = load_data()
    df["Total"] = df[["ENG Marks", "OOP Marks", "DBMS Marks"]].sum(axis=1)
    top = df.sort_values(by="Total",ascending=False).head(3)
    st.dataframe(top)
    fig, ax = plt.subplots()
    ax.bar(top["Name"],top["Total"])
    ax.set_title("Top Performers")
    ax.set_xlabel("Students")
    ax.set_ylabel("Total Marks")
    st.pyplot(fig)

# Weak students
def weak_students():
    df = load_data()
    df["Percentage"] = (df[["ENG Marks", "OOP Marks", "DBMS Marks"]].sum(axis=1) / 300) * 100
    weak = df[df["Percentage"] < 50]
    st.dataframe(weak)

# Export Summary Report
def generate_report():
    df = load_data()
    df['Total Obtained'] = df[['ENG Marks','OOP Marks','DBMS Marks']].sum(axis=1)
    df['Percentage'] = (df['Total Obtained']/300)*100
    df['Average'] = df[['ENG Marks','OOP Marks','DBMS Marks']].mean(axis=1)
    df['Grade'] = df.apply(assign_grade, axis=1)

    df.to_csv("student_report.csv", index=False)
    
    grade_count = df['Grade'].value_counts()
    plt.pie(grade_count.values,labels=grade_count.index,autopct='%1.1f%%')
    plt.title("Grade Distribution")
    plt.savefig("grade_distribution.png")
    plt.show()
    plt.close()
    print("Report and Graph generated and saved successfully")

# Export Class Report
def export_class_reports():
    df = load_data()
    classes = df['Class'].unique()
    df['Total Obtained'] = df[['ENG Marks','OOP Marks','DBMS Marks']].sum(axis=1)
    df['Average'] = df[['ENG Marks','OOP Marks','DBMS Marks']].mean(axis=1)
    for cls in classes:
        class_df = df[df['Class'] == cls]
        class_df.to_csv(f"class_{cls}_report.csv", index=False)
    
    class_avg = df.groupby('Class')['Total Obtained'].mean()
    plt.bar(class_avg.index, class_avg.values)
    plt.title("Class-wise Performance Comparison")
    plt.xlabel("Class")
    plt.ylabel("Average Marks")
    plt.savefig("class_performance.png")
    plt.show()
    plt.close()
    print("Performance chart saved as class_performance.png")
    print("Class reports generated successfully")



st.set_page_config(page_title="Student Analytics System",page_icon="logo.png",layout="wide")
col1, col2 = st.columns([1,10])
with col1:
    st.image('logo.png',width=50)
with col2: 
    st.title("Student Analytics System")

# -------------Menu for Users---------
menu = st.sidebar.selectbox("Select Option",["Dashboard","View Records","Add Student","Update Marks","Delete Student","Performance Calculation","Top Performers","Weak Students","Subject-wise Average","Class-wise Average","Generate Report","Export Class Reports"])

# --------DASHBOARD -----------
if menu == "Dashboard":
    df = load_data()
    df["Total"] = df[
        ["ENG Marks", "OOP Marks", "DBMS Marks"]
    ].sum(axis=1)
    total_students = len(df)
    avg_marks = round(df["Total"].mean(), 2)
    top_score = df["Total"].max()
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Students", total_students)
    col2.metric("Average Marks", avg_marks)
    col3.metric("Highest Score", top_score)
    st.subheader("Recently Entered Students")
    st.dataframe(df.tail(5))

# ----------- VIEW RECORDS -------------
elif menu == "View Records":
    st.header("All Student Records")
    df = load_data()
    st.dataframe(df)

# ---------------- ADD STUDENT -------------
elif menu == "Add Student":
    st.header("Add New Student")
    add_student()

# ---------------- UPDATE MARKS -------------
elif menu == "Update Marks":
    update_marks()

# ---------- DELETE STUDENT -------------
elif menu == "Delete Student":
    delete_student()

# ------------- PERFORMANCE CALCULATION ----------------
elif menu == "Performance Calculation":
    performance_calculation()

# --------- TOP PERFORMERS ----------------
elif menu == "Top Performers":
    st.header("Top Performing Students")
    topper_students()
# ---------------- WEAK STUDENTS ----------
elif menu == "Weak Students":
    st.header("Weak Students")
    weak_students()

# ---------------- SUBJECT-WISE AVERAGE --------
elif menu == "Subject-wise Average":
    st.header("Subject-wise Average")
    subject_wise_avg()

# ----------CLASS-WISE AVERAGE ----------------
elif menu == "Class-wise Average":
    st.header("Class-wise Performance Comparison")
    class_wise_average()
    
# ---------------- GENERATE REPORT-----------
elif menu == "Generate Report":
    st.header("Generate Summary Report")
    if st.button("Generate Report"):
        generate_report()
        st.success("student_report.csv generated successfully")
        st.image("grade_distribution.png",caption="Grade Distribution")

# ---------------- EXPORT CLASS REPORTS -----------
elif menu == "Export Class Reports":
    st.header("Export Class Reports")
    if st.button("Export Reports"):
        export_class_reports()
        st.success("Class Reports Generated Successfully")
        st.image("class_performance.png",caption="Class-wise Performance")