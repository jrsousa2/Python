# JUST TO REMEMBER HOW A TRACK IS ASSIGNED BY ID
# NO LONGER USING THAT
from os.path import exists
import Read_PL

def assign(rows=None):
   # THE XML DOESN'T HAVE THE ID, JUST THE PID
    col_names =  ["Arq", "ID"]
    dict = Read_PL.Read_PL(col_names,rows=rows)
    App = dict["App"]
    df = dict["DF"]

    # TEST LIST CREATION (list comprehension) 
    Arq = [x for x in df["Arq"]]
    ID = [x for x in df["ID"]]
    nbr_files = len(Arq)
  
    # BEGIN
    for i in range(nbr_files):
        if exists(Arq[i]):
           m = ID[i]
           track = App.GetITObjectByID(*m)