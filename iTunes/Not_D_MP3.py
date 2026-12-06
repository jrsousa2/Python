# TO USE THIS CODE, CREATE 3 PLAYLISTS FIRST, AS CREATING THEM FROM SCRATCH FAILS
# COMPARES IF FILENAMES MATCH THE TAGS (SYNCS FILENAMES WITH TAGS)
from os.path import exists

import sys
sys.path.insert(0, "D:\\Python\\Modules")

import Read_PL
import Files

# 1o ADICIONA TRACKS NA PLAYLIST
def diff_drive(rows=None):

    # CALLS FUNCTION
    col_names =  ["Arq"]
    dict = Read_PL.Read_xml(col_names,rows=rows)
    playlists = dict['PLs']
    df = dict['DF']
   
    # TEST LIST CREATION (list comprehension) 
    Arq = [x for x in df['Arq']]
    nbr_files = len(Arq)

    # PLAYLIST NAME
    PL_nm = "B-not_E_MP3"
    # CRIA PLAYLISTS 
    Diff_PL = Read_PL.Create_PL(PL_nm, recreate="y")

    # CHECKS WHICH FILES MEET THE CRITERIA
    # STATS
    print("Building lists of missing/not E:\\MP3 files")
    missing = [i for i in range(nbr_files) if not exists(Arq[i])]
    not_E_MP3 = [i for i in range(nbr_files) if exists(Arq[i]) and not Files.Is_DMP3(Arq[i])]
    nbr_files = len(not_E_MP3)

    # STATS
    print(len(missing),"missing files,",len(not_E_MP3),"not in E:\\MP3")
    
    for j in range(nbr_files):
        i = not_E_MP3[j]
        print("Adding file",j+1,"to playlist")
        if exists(Arq[i]) and not Files.Is_DMP3(Arq[i]):
           Read_PL.Add_file_to_PL(playlists,PL_nm,Arq[i])

# CALLS FUNC
diff_drive()