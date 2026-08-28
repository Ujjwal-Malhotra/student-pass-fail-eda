import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df=pd.read_csv("01_student_pass_fail.csv")
print(df.shape); print(df.dtypes); print(df.isna().sum()); print("Duplicates:",df.duplicated().sum())
clean=df.drop_duplicates().copy()
clean.loc[clean.study_hours<0,"study_hours"]=np.nan
clean.loc[(clean.attendance<0)|(clean.attendance>100),"attendance"]=np.nan
clean.loc[clean.assignments_completed<0,"assignments_completed"]=np.nan
clean.loc[(clean.previous_score<0)|(clean.previous_score>100),"previous_score"]=np.nan
for c in ["study_hours","attendance","assignments_completed","previous_score"]: clean[c]=clean[c].fillna(clean[c].median())
clean["study_attendance_score"]=(clean.study_hours/10*50)+(clean.attendance/100*50)
clean["assignment_completion_rate"]=clean.assignments_completed/10
clean["academic_readiness"]=0.5*(clean.previous_score/100)+0.3*(clean.study_hours/10)+0.2*(clean.attendance/100)
X=clean.drop(columns=["pass"]); y=clean["pass"]
clean.to_csv("cleaned_student_pass_fail.csv",index=False)
print("X shape:",X.shape,"y shape:",y.shape)
