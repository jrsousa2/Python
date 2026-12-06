# SUMMARIZES ALL OCCURRING GENRES IN THE TAG GENRE

import sys
sys.path.insert(0, "D:\\Python\\Modules")

#import Move
import Read_PL

def simple(df):
    # SPLIT GENRES AND COUNT FREQUENCIES
    df_genre = (
        df['Genre']
        .str.split("\\")
        .explode()
        .str.strip()
        .loc[lambda x: x != ""]
        .value_counts()
        .rename_axis("Genre")
        .reset_index(name="Count")
    )

    print(df_genre.to_string(index=False),"\n")

    df_genre.to_excel(
        r"D:\Python\Excel\summary.xlsx",
        index=False,
        header=True
    )

    # print(df_genre.to_csv(sep='\t', index=False))

def complex(df):
    # SPLIT GENRES AND COUNT FREQUENCIES
    df_genre = (
    df[['Arq', 'Genre']]
    .assign(Genre=lambda x: x['Genre'].str.split("\\"))
    .explode('Genre')
    .assign(Genre=lambda x: x['Genre'].str.strip())
    .query("Genre != ''")
    )

    # SUMMARY
    summary = df_genre['Genre'].value_counts().rename_axis("Genre").reset_index(name="Count")

    # TOTALS
    total_genres = summary['Count'].sum()
    total_tracks = df_genre['Arq'].nunique()

    print(summary.to_string(index=False))
    print("-" * 25)
    print(f"Total genres: {total_genres}")
    print(f"Total distinct tracks: {total_tracks}")    

def Different_case(df):
    # SPLIT GENRES
    df_genre = (
        df[['Arq', 'Genre']]
        .assign(Genre=lambda x: x['Genre'].str.split("\\"))
        .explode('Genre')
        .assign(Genre=lambda x: x['Genre'].str.strip())
        .query("Genre != ''")
    )

    # NORMALIZE CASE FOR GROUPING
    df_genre['Normalized'] = df_genre['Genre'].str.casefold()

    # COUNT EACH EXACT SPELLING
    counts = (
        df_genre.groupby(['Normalized', 'Genre'])
        .agg(Count=('Genre', 'size'), Files=('Arq', 'nunique'))
        .reset_index()
    )

    # KEEP GROUPS WITH DIFFERENT CASES ACROSS 2+ FILES
    valid = (
        counts.groupby('Normalized')
        .agg(Variations=('Genre', 'nunique'),
             Files=('Files', 'sum'))
    )

    valid = valid[
        (valid['Variations'] > 1) &
        (valid['Files'] >= 2)
    ].index

    counts = counts[counts['Normalized'].isin(valid)].copy()

    # ORDER GROUPS BY TOTAL OCCURRENCES
    counts['GroupCount'] = counts.groupby('Normalized')['Count'].transform('sum')

    counts = counts.sort_values(
        ['GroupCount', 'Count', 'Normalized', 'Genre'],
        ascending=[False, False, True, True]
    )

    # EXPORT ONE COLUMN, WITHOUT DUPLICATES
    output = counts[['Genre']]

    output.to_excel(
        r"D:\Python\Excel\Different_case.xlsx",
        index=False
    )

    print(output.to_string(index=False))

def Different_case2(df):
    # SPLIT GENRES
    df_genre = (
        df[['Arq', 'Genre']]
        .assign(Genre=lambda x: x['Genre'].str.split("\\"))
        .explode('Genre')
        .assign(Genre=lambda x: x['Genre'].str.strip())
        .query("Genre != ''")
        .copy()
    )

    # IDENTIFY CASE-INSENSITIVE GROUPS WITH DIFFERENT SPELLINGS
    df_genre['Normalized'] = df_genre['Genre'].str.casefold()

    different = df_genre[
        df_genre.groupby('Normalized')['Genre']
        .transform('nunique') > 1
    ].drop(columns='Normalized')

    # EXPORT TO EXCEL
    different.to_excel(
        r"D:\Python\Excel\Different_case.xlsx",
        index=False
    )

    print(f"Different-case entries found: {len(different)}")

def Summarize_genre(rows=None):
    # CALLS FUNCTION
    col_names =  ["Arq", "Genre"]
    dict = Read_PL.Read_xml(col_names,rows=rows)
    df = dict['DF']

    # simple(df)
    Different_case(df)

    # print(df_genre.to_string(index=False),"\n")

Summarize_genre(rows=None)