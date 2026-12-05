import re,sys
R=[(r'\b([Ll])esson two twenty eight\b',r'\1esson 228'),(r'\b([Ll])esson two twenty seven\b',r'\1esson 227'),(r'\b([Ll])esson two twenty six\b',r'\1esson 226'),(r'\b([Ll])esson two twenty five\b',r'\1esson 225'),(r'\b([Ll])essons two twenty four to two twenty seven\b',r'\1essons 224 to 227'),(r'\b([Ll])esson two twenty four\b',r'\1esson 224'),
(r'\blab two twenty eight\b','lab228'),(r'\bdevops dash A I\b','devops-ai'),(r'\bit dash waves\b','it-waves'),(r'\bopen S S L\b','OpenSSL'),(r'\bengine X\b','nginx'),(r'\bM C thirty one\b','MC31'),(r'\bM C thirty two\b','MC32'),
(r'\bdash l\b','-l'),(r'\bdash t\b','-t'),(r'\bsix hundred\b','600'),(r'\bversion two\b','version 2'),(r'\bC I\b','CI'),(r'\bA I\b','AI'),(r'\bserver name\b','server_name'),(r'\b[Ff]ive of five\b','5 of 5'),(r'\b[Zz]ero of five\b','0 of 5'),(r'\bOne of five\b','1 of 5'),(r'\bTwo of five\b','2 of 5'),(r'\bThree of five\b','3 of 5'),(r'\bFour of five\b','4 of 5')]
N={'four':'224','five':'225','six':'226','seven':'227','eight':'228'}
R.append((r'\btwo twenty (four|five|six|seven|eight)\b',lambda m:N[m.group(1)]))
t=open(sys.argv[1]).read()
for a,b in R: t=re.sub(a,b,t)
open(sys.argv[2],'w').write(t)
