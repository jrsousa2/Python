# CHECKS ARTISTS THAT ARE IN BRASIL AND INTL AT THE SAME TIME BASED ON THE GENRE
from os.path import exists

import sys
sys.path.insert(0, "D:\\Python\\Modules")

# import Cover_logic
from Files import Is_DMP3
import Read_PL

# MAIN CODE
def Brasil_conflict(rows=None):
    # CALLS FUNCTION
    col_names =  ["Pos","Arq","Art","Genre"]
    dict = Read_PL.Read_xml(col_names,rows=rows)
    df = dict['DF']
    # App = dict['App']
    playlists = dict['PLs']

    # EXCLUDE FILES THAT DO NOT EXIST
    df = df[df['Arq'].apply(exists)].copy()

    # CHANGE POS TYPE TO INTEGER
    df['Pos'] = df['Pos'].astype(int)

    # CREATES BRASIL FLAG COL. SUBDIR
    df.loc[df['Genre'].str.contains("Brasil"), 'Is_Brasil'] = True
    df.Is_Brasil = df.Is_Brasil.fillna(False)

    # CREATES COL. 
    df['Art_lower'] = df['Art'].str.lower()
    df['Dist'] = df.groupby('Art_lower')['Is_Brasil'].transform("nunique").astype(int)

    # SORTS DF
    df = df.sort_values(['Dist','Art_lower'], ascending=[False,True])

    # CREATES DISTINCT LIST
    Arq = [x for x in df['Arq']]
    Is_Brasil = [x for x in df['Is_Brasil']]
    Dist = [x for x in df['Dist']]

    # MESSAGE
    print("\nNumber of artists that show in both Brasil and Intl:",Dist.count(2),"\n")

    # 2o SYNC THE TAGS and key !='Cover'
    PL_BR = "B_in_Brasil"
    PL_not_BR = "B_not_in_Brasil"
    Pop = Read_PL.Create_PL(PL_BR,recreate="Y")
    Pop = Read_PL.Create_PL(PL_not_BR,recreate="Y")

    for i in range(0,len(Dist)):
        if Dist[i]==2 and exists(Arq[i]) and Is_DMP3(Arq[i]):
           if Is_Brasil[i]:
              Read_PL.Add_file_to_PL(playlists,PL_BR,Arq[i])  
           else:
               Read_PL.Add_file_to_PL(playlists,PL_not_BR,Arq[i])  

# CHAMA PROGRAM
Brasil_conflict()