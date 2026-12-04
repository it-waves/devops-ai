import re,sys
R=[(r'\bM C twenty seven\b','MC27'),(r'\bK Q L\b','KQL'),(r'\bI A M\b','IAM'),(r'\bN S G\b','NSG'),(r'\bS S H\b','SSH'),(r'\bH T T P S\b','HTTPS'),(r'\bH T T P\b','HTTP'),(r'\bA P I\b','API'),(r'\bI D\b','ID'),
(r'\blab two oh eight, ID\b','lab208-id'),(r'\blab two oh eight\b','lab208'),(r'\bsetup dot s h\b','setup.sh'),(r'\bcheck dot s h\b','check.sh'),(r'\bclean dot s h\b','clean.sh'),
(r'\bweb sites port\b','WEBSITES_PORT'),(r'\bWeb sites port\b','WEBSITES_PORT'),(r'\bF one\b','F1'),(r'\bnine thousand nine hundred ninety nine\b','9999'),(r'\bport eighty eighty\b','port 8080'),(r'\beighty eighty\b','8080'),(r'\bfour four three\b','443'),(r'\bdestination port, twenty two\b','destination port, 22'),
(r'\bport twenty two\b','port 22'),(r'\bS S H rule\b','SSH rule')]
t=open(sys.argv[1]).read()
for a,b in R: t=re.sub(a,b,t)
open(sys.argv[2],'w').write(t)
