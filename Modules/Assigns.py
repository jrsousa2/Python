# Word replacements
Kw = {}

# DON'T CHANGE THE FIRST 10 POSITIONS BELOW */
# String replacement
Kw["ck"]="k"
Kw["ie"]="i"
Kw["ei"]="i"
Kw["ks"]="x"
Kw["sch"]="x"
Kw["ch"]="x"
Kw["sh"]="x"
Kw["in' "]="in "
Kw["in` "]="in "
Kw["ing "]="in "

# Brackets tem que vir primeiro
Kw["("]=" "
Kw[")"]=" "
Kw["["]=" "
Kw["]"]=" "

delim = " ^ "
# artist logic
Kw["+"] = delim
Kw[","] = delim
Kw["&"] = delim
Kw["e"] = delim
Kw["y"] = delim
Kw["\\"] = delim
Kw["/"] = delim
Kw["-"] = delim
Kw["feat."] = delim
Kw["ft."] = delim
Kw["ft"] = delim
Kw["featuring"] = delim
Kw["feat"] = delim
Kw["vs."] = delim
Kw["vs"] = delim
Kw["and"] = delim
Kw["with"] = delim
Kw["presents"] = delim
Kw["present"] = delim
Kw["pres."] = delim
Kw["com"] = delim
Kw["part."] = delim
Kw["com participação especial de"] = delim
Kw["participação especial de"] = delim
Kw["participação especial"] = delim
Kw["participação de"] = delim
Kw["participação"] = delim

# word replacement: 
# THEY ARE REPLACED ONLY IF THEY ARE PRECEDED/SUCCEEDED BY SPACES 
Kw["the"]=""
Kw["o"]=""
Kw["a"]=""
Kw["'"]=""
Kw["os"]=""
Kw["as"]=""
Kw["dj"]=""
Kw["version"]="" 
Kw["remastered"]=""
Kw["single"]=""
Kw["inch"] = ""
Kw["''"] = ""
Kw["rmx"] = "renix"
Kw["junior "]="jr"
Kw["you"]="u"
Kw["volume"]="vol"
Kw["to"]="2"
Kw["one"]="1"
Kw["two"]="2"
Kw["three"]="3"
Kw["four"]="4"
Kw["five"]="5"
Kw["six"]="6"
Kw["seven"]="7"
Kw["eight"]="8"
Kw["nine"]="9"
Kw["ten"]="10"
Kw["twenty"]="20"
Kw["thirty"]="30"
Kw["forty"]="40"
Kw["fifty"]="50"
Kw["sixty"]="60"
Kw["seventy"]="70"
Kw["eighty"]="80"
Kw["ninety"]="90"

# GREATEST HITS
Great = []
Great.append('best of')
Great.append('perfil')
Great.append('grandes')
Great.append('melhor')
Great.append('lo mejor')
Great.append(' mejor ')
Great.append('sempre')
Great.append('anniversary')
Great.append('anniversaire')
Great.append('recordings')
Great.append('retrospective')
Great.append('rhino hi-five')
Great.append('rhino hi five')
Great.append('maiores')
Great.append('sucesso')
Great.append('singles')
Great.append('gold')
Great.append('hits')
Great.append('classics')
Great.append('concert')
Great.append('collect')
Great.append('coletânea')
Great.append('coleção')
Great.append('collection')
Great.append('millenium')
Great.append('maxxim')
Great.append('ultimate')
Great.append('anthology')
Great.append('antologia')
Great.append('complete')
Great.append('compilation')
Great.append('seleção')
Great.append('selecao')
Great.append('edição')
Great.append('edition')
Great.append('exitos')
Great.append('éxitos')
Great.append('70')
Great.append('80')
Great.append('90')
Great.append('especial')
Great.append(' tour ')
Great.append(' years ')
Great.append(' anos ')
Great.append('platinum')
Great.append('série')
Great.append('series')
Great.append('mtv')
Great.append('essential')
Great.append('essencial')
Great.append('20 mais')
Great.append('historia')
Great.append('design of a decade')


# Nice cover
Nice_lst = []
Nice_lst.append('7 melhores')
Nice_lst.append('jovem pan')
Nice_lst.append('melhores jp')
Nice_lst.append('soundtrack')
Nice_lst.append(' ost ')
Nice_lst.append('motion picture')

# GENRE STANDARDIZATION REPLACEMENTS
replacements = {
        "brazilian": "Brasil",
        "rock & roll": "Rock",
        "alt. rock": "Alternative\\Rock",
        "hip hop": "Hip-Hop",
        "rnb": "R&B",
        "rhythm & blues": "R&B",
        "contemporary": "",
        "bossanova": "Bossa Nova",
        "reggae-pop": "Reggae\\Pop",
        "mpb": "MPB",
        "pop": "Pop",
        "rock": "Rock",
        "dance": "Dance",
        "dance-pop": "Dance\\Pop",
        "club-house": "Club House",
        "favorite": "Favorite",
        "house": "House",
        "r&b": "R&B",
        "eurodance": "Eurodance",
        "euro-disco": "Eurodisco",
        "trance": "Trance",
        "iphone": "iPhone",
        "live": "Live",
        "onehitwonders": "OneHitWonders",
        "synth-pop": "Synth-Pop",
        "tech house": "Tech House",
        "dancehall": "Dancehall",
        "slow": "Slow",
        "instrumental": "Instrumental",
        "synthpop": "SynthPop",
        "post punk": "Post Punk",
        "hard house": "Hard House",
        "deutsch": "Deutsch",
        "future house": "Future House",
        "j-pop": "J-Pop",
        "dance oldskool": "Dance Oldskool"
    }