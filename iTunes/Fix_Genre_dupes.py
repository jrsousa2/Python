# FIXES DUPE ENTRIES IN THE GENRE TAG
# FOR EXAMPLE, IF GENRE=Rap/Rap -> GENRE=Rap (IT ALSO FIXES THE CASE AND THE ORDER OF THE GENRE)

from os.path import exists

import sys
sys.path.insert(0, "D:\\Python\\Modules")

#import Move
import Read_PL
import Tags
import Files

# counts the number of non-empty genre elements in a string separated by backslashes
def Genre_count(Genre):
    lst = Genre.split("\\")
    new_lst = [x for x in lst if x.strip() != ""]
    count = len(new_lst)
    return count

def Genres_changed(old, new):
    # SPLIT GENRES
    old_lst = [x.strip() for x in old.split("\\") if x.strip()]
    new_lst = [x.strip() for x in new.split("\\") if x.strip()]

    # ORDER CASE-INSENSITIVELY
    old_lst = sorted(old_lst, key=str.casefold)
    new_lst = sorted(new_lst, key=str.casefold)

    # COMPARE CASE-SENSITIVELY
    return not (old_lst == new_lst)

def Fix_genre(rows=None):
    # CALLS FUNCTION
    col_names =  ["Arq","Genre","PID"]
    dict = Read_PL.Read_xml(col_names,rows=rows)
    App = dict['App']
    playlists = dict['PLs']
    df = dict['DF']

    # TEST LIST CREATION (list comprehension) 
    Arq = [x for x in df['Arq']]
    Genre = [x for x in df['Genre']]
    PID = [x for x in df['PID2']]
    nbr_files = len(Arq)

    # CHAMA A FUNCAO QUE CRIA A PL
    # CRIA PLAYLIST APENAS SE HOUVER ARQUIVOS 
    Dupe_Genre_PL_name = "B-Dupe_Genre"
    Reordered_Genre_PL_name = "B-Reordered_Genre"
    if len(Arq)>0:
        Dupe_Genre_PL = Read_PL.Create_PL(Dupe_Genre_PL_name,recreate="N")
        # Reordered_Genre_PL = Read_PL.Create_PL(Reordered_Genre_PL_name,recreate="N")

    # BREAK LINE
    print()

    cnt = 0
    dupes = 0
    reordered = 0
    for i in range(nbr_files):
        m = PID[i]
        track = App.LibraryPlaylist.Tracks.ItemByPersistentID(*m)
        # track = App.GetITObjectByID(*m)
        file_exists = exists(Arq[i])
        if Files.Is_DMP3(Arq[i]) and file_exists and Arq[i]==track.Location:
           Cur_Genre = Genre[i]
           init_count = Genre_count(Cur_Genre)
           if (i+1) % 100==0:
                print("\nChecking file",i+1,"of",nbr_files)
           # THE BELOW FUNCTION FIXES THE GENRE TAG
           # IT CAN BE EITHER THE REMOVAL OF A DUPE ENTRY, OR THE ORDER OF THE GENRES IN THE TAG
           # IF A DUPE WAS FOUND, IT'S ADDED TO A PLAYLIST FOR DOUBLECHECKING
           New_Genre = Tags.Add_to_tag(track,"",Tag="Genre")
           # THE LOGIC HERE IS THAT IF THE GENRE CHANGES, THEN A DUPE WORD WAS REMOVED
           # SINCE ONLY A BLANK WAS BEING ADDED TO THE GENRE
           # WE STILL CHECK THE COUNTS, BECAUSE MAYBE JUST A "/" WAS ADDED (OR THE ORDER CHANGED)
           if New_Genre != "":
              cnt = cnt + 1
              print(f"\nModified {cnt} files:",Files.file_wo_ext(Arq[i])," -- GENRE:",Genre[i],"->",New_Genre)
              final_count = Genre_count(New_Genre)
              if Genres_changed(Cur_Genre, New_Genre):
                 mudou = True
              if init_count>final_count:
                 dupes = dupes + 1
                 Read_PL.Add_track_to_PL(playlists,Dupe_Genre_PL_name,track) 
              else:
                  reordered = reordered + 1
                  # Read_PL.Add_track_to_PL(playlists,Reordered_Genre_PL_name,track)   
    # THE END
    print("\nAdded",dupes,"files with dupe genres to the playlist") 
    print("Added",reordered,"files with reordered genres to the playlist\n")          

# CALLS FUNC
Fix_genre(rows=None)