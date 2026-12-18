import random
bruinsgf=3.1
bruinsga=2.56
bruinspoints=0
bruins=3
bruins2=2
sabresgf=2.6
sabresga=3.26
sabrespoints=0
sabres=3
sabres2=4
redwingsgf=2.7
redwingsga=3.09
redwingspoints=0
redwings=3
redwings2=4
panthersgf=4.0
panthersga=2.76
pantherspoints=0
panthers=4
panthers2=2
canadiensgf=2.2
canadiensga=3.65
canadienspoints=0
canadiens=3
canadiens2=4
senatorsgf=2.8
senatorsga=3.18
senatorspoints=0
senators=3
senators2=3
lightninggf=3.4
lightningga=2.51
lightningpoints=0
lightning=4
lightning2=2
mapleleafsgf=3.5
mapleleafsga=2.53
mapleleafspoints=0
mapleleafs=4
mapleleafs2=2
hurricanesgf=3.5
hurricanesga=2.29
hurricanespoints=0
hurricanes=4
hurricanes2=2
bluejacketsgf=3
bluejacketsga=3.39
bluejacketspoints=0
bluejackets=3
bluejackets2=3
devilsgf=2.8
devilsga=3.28
devilspoints=0
devils=3
devils2=4
islandersgf=2.4
islandersga=2.42
islanderspoints=0
islanders=3
islanders2=3
rangersgf=3.0
rangersga=2.56
rangerspoints=0
rangers=3
rangers2=2
flyersgf=2.5
flyersga=3.11
flyerspoints=0
flyers=3
flyers2=4
penguinsgf=3.3
penguinsga=2.36
penguinspoints=0
penguins=4
penguins2=2
capitalsgf=3.2
capitalsga=2.53
capitalspoints=0
capitals=3
capitals2=2
coyotesgf=2.7
coyotesga=2.84
coyotespoints=0
coyotes=3
coyotes2=4
blackhawksgf=2.5
blackhawksga=3.14
blackhawkspoints=0
blackhawks=3
blackhawks2=4
avalanchegf=4.1
avalanchega=2.83
avalanchepoints=0
avalanche=4
avalanche2=2
wildgf=3.8
wildga=2.77
wildpoints=0
wild=4
wild2=2
starsgf=2.9
starsga=2.85
starspoints=0
stars=3
stars2=3
predatorsgf=3.1
predatorsga=2.49
predatorspoints=0
predators=3
predators2=2
bluesgf=3.4
bluesga=2.61
bluespoints=0
blues=4
blues2=2
jetsgf=2.9
jetsga=2.83
jetspoints=0
jets=3
jets2=3
ducksgf=2.9
ducksga=2.62
duckspoints=0
ducks=3
ducks2=2
kingsgf=2.8
kingsga=2.6
kingspoints=0
kings=3
kings2=2
oilersgf=3.3
oilersga=3.18
oilerspoints=0
oilers=3
oilers2=3
flamesgf=3.2
flamesga=2.3
flamespoints=0
flames=3
flames2=2
sharksgf=2.8
sharksga=2.8
sharkspoints=0
sharks=3
sharks2=3
krakengf=2.6
krakenga=3.26
krakenpoints=0
kraken=3
kraken2=4
canucksgf=2.4
canucksga=2.52
canuckspoints=0
canucks=3
canucks2=3
goldenknightsgf=3.3
goldenknightsga=2.82
goldenknightspoints=0
goldenknights=3
goldenknights2=2
tm1points=0
tm2points=0
team1=input("Team one initals")
team2=input("Team two initals")
if team1=="sabres": 
  line="Sabres"
  tm1ga=sabresga
  tm1gf=sabresgf
  tm1=sabres
  tm12=sabres2
elif team1=="bruins":
  line="Bruins"
  tm1ga=bruinsga
  tm1gf=bruinsgf
  tm1=bruins
  tm12=bruins2
elif team1=="redwings":
  line="Red Wings"
  tm1ga=redwingsga
  tm1gf=redwingsgf
  tm1=redwings
  tm12=redwings2
elif team1=="panthers":
  line="Panthers"
  tm1ga=panthersga
  tm1gf=panthersgf
  tm1=panthers
  tm12=panthers2
elif team1=="canadiens":
  line="Canadiens"
  tm1ga=canadiensga
  tm1gf=canadiensgf
  tm1=canadiens
  tm12=canadiens2
elif team1=="senators":
  line="Senators"
  tm1ga=senatorsga
  tm1gf=senatorsgf
  tm1=senators
  tm12=senators2
elif team1=="lightning":
  line="Lightning"
  tm1ga=lightningga
  tm1gf=lightninggf
  tm1=lightning
  tm12=lightning2
elif team1=="mapleleafs":
  line="Maple Leafs"
  tm1ga=mapleleafsga
  tm1gf=mapleleafsgf
  tm1=mapleleafs
  tm12=mapleleafs2
elif team1=="hurricanes":
  line="Hurricanes"
  tm1ga=hurricanesga
  tm1gf=hurricanesgf
  tm1=hurricanes
  tm12=hurricanes2
elif team1=="bluejackets":
  line="Blue Jackets"
  tm1ga=bluejacketsga
  tm1gf=bluejacketsgf
  tm1=bluejackets
  tm12=bluejackets2
elif team1=="devils":
  line="Devils"
  tm1ga=devilsga
  tm1gf=devilsgf
  tm1=devils
  tm12=devils2
elif team1=="islanders":
  line="Islanders"
  tm1ga=islandersga
  tm1gf=islandersgf
  tm1=islanders
  tm12=islanders2
elif team1=="rangers":
  line="Rangers"
  tm1ga=rangersga
  tm1gf=rangersgf
  tm1=rangers
  tm12=rangers2
elif team1=="flyers":
  line="Flyers"
  tm1ga=flyersga
  tm1gf=flyersgf
  tm1=flyers
  tm12=flyers2
elif team1=="penguins":
  line="Penguins"
  tm1ga=penguinsga
  tm1gf=penguinsgf
  tm1=penguins
  tm12=penguins2
elif team1=="capitals":
  line="Capitals"
  tm1ga=capitalsga
  tm1gf=capitalsgf
  tm1=capitals
  tm12=capitals2
elif team1=="coyotes":
  line="Coyotes"
  tm1ga=coyotesga
  tm1gf=coyotesgf
  tm1=coyotes
  tm12=coyotes2
elif team1=="blackhawks":
  line="Blackhawks"
  tm1ga=blackhawksga
  tm1gf=blackhawksgf
  tm1=blackhawks
  tm12=blackhawks2
elif team1=="avalanche":
  line="Avalanche"
  tm1ga=avalanchega
  tm1gf=avalanchegf
  tm1=avalanche
  tm12=avalanche2
elif team1=="stars":
  line="Stars"
  tm1ga=starsga
  tm1gf=starsgf
  tm1=stars
  tm12=stars2
elif team1=="wild":
  line="Wild"
  tm1ga=wildga
  tm1gf=wildgf
  tm1=wild
  tm12=wild2
elif team1=="predators":
  line="Predators"
  tm1ga=predatorsga
  tm1gf=predatorsgf
  tm1=predators
  tm12=predators2
elif team1=="blues":
  line="Blues"
  tm1ga=bluesga
  tm1gf=bluesgf
  tm1=blues
  tm12=blues2
elif team1=="jets":
  line="Jets"
  tm1ga=jetsga
  tm1gf=jetsgf
  tm1=jets
  tm12=jets2
elif team1=="ducks":
  line="Ducks"
  tm1ga=ducksga
  tm1gf=ducksgf
  tm1=ducks
  tm12=ducks2
elif ans=="flames":
  line="Flames"
  tm1ga=flamesga
  tm1gf=flamesgf
  tm1=flames
  tm12=flames2
elif ans=="oilers":
  line="Oilers"
  tm1ga=oilersga
  tm1gf=oilersgf
  tm1=oilers
  tm12=oilers2
elif ans=="kings":
  line="Kings"
  tm1ga=kingsga
  tm1gf=kingsgf
  tm1=kings
  tm12=kings2
elif ans=="sharks":
  line="Sharks"
  tm1ga=sharksga
  tm1gf=sharksgf
  tm1=sharks
  tm12=sharks2
elif ans=="kraken":
  line="Kraken"
  tm1ga=krakenga
  tm1gf=krakengf
  tm1=kraken
  tm12=kraken2
elif ans=="canucks":
  line="Canucks"
  tm1ga=canucksga
  tm1gf=canucksgf
  tm1=canucks
  tm12=canucks2
else:
  line="Golden Knights"
  tm1ga=goldenknightsga
  tm1gf=goldenknightsgf
  tm1=goldenknights
  tm12=goldenknights2
#Tm2
if team2=="sabres": 
  line="Sabres"
  tm2ga=sabresga
  tm2gf=sabresgf
  tm2=sabres
  tm22=sabres2
elif team2=="bruins":
  line2="Bruins"
  tm2ga=bruinsga
  tm2gf=bruinsgf
  tm2=bruins
  tm22=bruins2
elif team2=="redwings":
  line2="Red Wings"
  tm2ga=redwingsga
  tm2gf=redwingsgf
  tm2=redwings
  tm22=redwings2
elif team2=="panthers":
  line2="Panthers"
  tm2ga=panthersga
  tm2gf=panthersgf
  tm2=panthers
  tm22=panthers2
elif team2=="canadiens":
  line2="Canadiens"
  tm2ga=canadiensga
  tm2gf=canadiensgf
  tm2=canadiens
  tm22=canadiens2
elif team2=="senators":
  line2="Senators"
  tm2ga=senatorsga
  tm2gf=senatorsgf
  tm2=senators
  tm22=senators2
elif team2=="lightning":
  line2="Lightning"
  tm2ga=lightningga
  tm2gf=lightninggf
  tm2=lightning
  tm22=lightning2
elif team2=="mapleleafs":
  line2="Maple Leafs"
  tm2ga=mapleleafsga
  tm2gf=mapleleafsgf
  tm2=mapleleafs
  tm22=mapleleafs2
elif team2=="hurricanes":
  line2="Hurricanes"
  tm2ga=hurricanesga
  tm2gf=hurricanesgf
  tm2=hurricanes
  tm22=hurricanes2
elif team2=="bluejackets":
  line2="Blue Jackets"
  tm2ga=bluejacketsga
  tm2gf=bluejacketsgf
  tm2=bluejackets
  tm22=bluejackets2
elif team2=="devils":
  line2="Devils"
  tm2ga=devilsga
  tm2gf=devilsgf
  tm2=devils
  tm22=devils2
elif team2=="islanders":
  line2="Islanders"
  tm2ga=islandersga
  tm2gf=islandersgf
  tm2=islanders
  tm22=islanders2
elif team2=="rangers":
  line2="Rangers"
  tm2ga=rangersga
  tm2gf=rangersgf
  tm2=rangers
  tm22=rangers2
elif team2=="flyers":
  line2="Flyers"
  tm2ga=flyersga
  tm2gf=flyersgf
  tm2=flyers
  tm22=flyers2
elif team2=="penguins":
  line2="Penguins"
  tm2ga=penguinsga
  tm2gf=penguinsgf
  tm2=penguins
  tm22=penguins2
elif team2=="capitals":
  line2="Capitals"
  tm2ga=capitalsga
  tm2gf=capitalsgf
  tm2=capitals
  tm22=capitals2
elif team2=="coyotes":
  line2="Coyotes"
  tm2ga=coyotesga
  tm2gf=coyotesgf
  tm2=coyotes
  tm22=coyotes2
elif team2=="blackhawks":
  line2="Blackhawks"
  tm2ga=blackhawksga
  tm2gf=blackhawksgf
  tm2=blackhawks
  tm22=blackhawks2
elif team2=="avalanche":
  line2="Avalanche"
  tm2ga=avalanchega
  tm2gf=avalanchegf
  tm2=avalanche
  tm22=avalanche2
elif team2=="stars":
  line2="Stars"
  tm2ga=starsga
  tm2gf=starsgf
  tm2=stars
  tm22=stars2
elif team2=="wild":
  line2="Wild"
  tm2ga=wildga
  tm2gf=wildgf
  tm2=wild
  tm22=wild2
elif team2=="predators":
  line2="Predators"
  tm2ga=predatorsga
  tm2gf=predatorsgf
  tm2=predators
  tm22=predators2
elif team2=="blues":
  line2="Blues"
  tm2ga=bluesga
  tm2gf=bluesgf
  tm2=blues
  tm22=blues2
elif team2=="jets":
  line2="Jets"
  tm2ga=jetsga
  tm2gf=jetsgf
  tm2=jets
  tm22=jets2
elif team2=="ducks":
  line2="Ducks"
  tm2ga=ducksga
  tm2gf=ducksgf
  tm2=ducks
  tm22=ducks2
elif ans=="flames":
  line2="Flames"
  tm2ga=flamesga
  tm2gf=flamesgf
  tm2=flames
  tm22=flames2
elif ans=="oilers":
  line2="Oilers"
  tm2ga=oilersga
  tm2gf=oilersgf
  tm2=oilers
  tm22=oilers2
elif ans=="kings":
  line2="Kings"
  tm2ga=kingsga
  tm2gf=kingsgf
  tm2=kings
  tm22=kings2
elif ans=="sharks":
  line2="Sharks"
  tm2ga=sharksga
  tm2gf=sharksgf
  tm2=sharks
  tm22=sharks2
elif ans=="kraken":
  line2="Kraken"
  tm2ga=krakenga
  tm2gf=krakengf
  tm2=kraken
  tm22=kraken2
elif ans=="canucks":
  line2="Canucks"
  tm2ga=canucksga
  tm2gf=canucksgf
  tm2=canucks
  tm22=canucks2
else:
  line2="Golden Knights"
  tm2ga=goldenknightsga
  tm2gf=goldenknightsgf
  tm2=goldenknights
  tm22=goldenknights2
#Game Sim
games=100000
for i in range(games):
  gf=tm1gf+tm2ga
  gf/=2
  gfaddition1=random.randint(1,3)
  if gfaddition1==1:
    gfsubtraction=random.randint(1,tm1)
    gf-=gfsubtraction
  elif gfaddition1==2:
    gfaddition=random.randint(1,tm12)
    gf+=gfaddition
  else:
    gf+=0
  ga=tm2gf+tm1ga
  ga/=2
  gaaddition1=random.randint(1,3)
  if gaaddition1==1:
    gasubtraction=random.randint(1,tm2)
    ga-=gasubtraction
  elif gaaddition1==2:
    gaaddition=random.randint(1,tm22)
    ga+=gaaddition
  else:
    ga+=0
  if gf>ga:
    tm1points+=2
  elif gf==ga: 
    tie=random.randint(1,2)
    if tie == 1:
      tm1points+=2
    else:
      tm2points+=2
  else:
    tm2points+=2
if tm1points > tm2points:
  tm1gameswon=tm1points/2
  tm2gameswon=tm2points/2
  tm1gameswon/=games
  tm2gameswon/=games
  print("The")
  print(line)
  print("have a")
  print(tm1gameswon)
  print("percent chance of winning, while the")
  print(line2)
  print("have a")
  print(tm2gameswon)
  print("percent chance of winning.")
else:
  tm1gameswon=tm1points/2
  tm2gameswon=tm2points/2
  tm1gameswon/=games
  tm1gameswon*=100
  tm2gameswon/=games
  tm2gameswon*=100
  print("The")
  print(line2)
  print("have a")
  print(tm2gameswon)
  print("percent chance of winning, while the")
  print(line)
  print("have a")
  print(tm1gameswon)
  print("percent chance of winning.")
  