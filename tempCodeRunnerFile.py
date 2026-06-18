import pandas as pd
data = pd.read_csv('studentsInfo.csv')
df = pd.DataFrame(data)
df.columns = ['Student ID','Name','Class','Marks']
    
df.to_csv('studentsInfo.csv',index=False)