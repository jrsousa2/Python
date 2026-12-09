# REVIEWS TAGGED FILE THAT HAVE SINCE CHANGED
# AND WHERE THE FILE NAME NO LONGER MATCHES THE TRACK
from os.path import exists

import sys
sys.path.insert(0, "D:\\Python\\Modules")

import Read_PL
import Tags

# ADDS TRACKS TO PLAYLIST
def review_tags(PL_name=None,PL_nbr=None,Do_lib=False,XML=False,rows=None):

   # CALLS FUNCTION
    if not XML:
        col_names = ["Arq","ID"]
        dict = Read_PL.Read_PL(col_names,PL_name=PL_name,PL_nbr=PL_nbr,Do_lib=Do_lib,rows=rows)
    else:
        col_names =  ["Arq", "PID"]
        dict = Read_PL.Read_xml(col_names,rows=rows)

    # VARS   
    App = dict["App"]
    playlists = dict["PLs"]
    df = dict["DF"]

    # EXCLUDE FILES THAT DO NOT EXIST
    df = df[df['Arq'].apply(exists)].copy()

   # TEST LIST CREATION (list comprehension) 
    Arq = [x for x in df["Arq"]]
    if XML:
        PID = [x for x in df["PID2"]]
    else:
        ID = [x for x in df["ID"]]
    nbr_files = len(Arq)
  
    # PLAYLIST NAMES
    Mistag_PL_nm = "C_Incorrectly_tagged"

    # CRIA PLAYLISTS 
    Mistag_PL = Read_PL.Create_PL(Mistag_PL_nm, recreate="N")

    # BEGIN
    for i in range(nbr_files):
        if XML:
            m = PID[i]
            track = App.LibraryPlaylist.Tracks.ItemByPersistentID(*m)
        else:
            m = ID[i]
            track = App.GetITObjectByID(*m)  
        
        # METADATA
        if (i+1) % 1000==0:
            tag_song = track.Artist + " - " + track.Name
            print("\nChecking file",i+1,"of",nbr_files,"->",Arq[i])
            print("Tags->", tag_song)
        
        dict = Tags.file_tag_comp(track)
        match = dict["match"]

        # ONLY CASES 2 AND 3 LEAD TO CHANGING THE TAGS (1 CHANGES THE FILE NAME INSTEAD)
        # and "Tag_file_match" not in track.Grouping
        tagged_with_match = "Tag_file_match" in track.Grouping
        if tagged_with_match and not match:
            Read_PL.Add_track_to_PL(playlists,Mistag_PL_nm,track)

# CALLS FUNC
if __name__ == "__main__":
   review_tags(XML=True,rows=None)