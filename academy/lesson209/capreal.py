import re,sys
R=[(r'\bM C twenty eight\b','MC28'),(r'\bN S G\b','NSG'),(r'\bN A T\b','NAT'),(r'\bC I D R\b','CIDR'),(r'\bH T T P S\b','HTTPS'),(r'\bA P I\b','API'),(r'\bT C P\b','TCP'),(r'\bT L S\b','TLS'),(r'\bO K\b','OK'),(r'\bR T private\b','rt-private'),
(r'\bten dot zero dot zero dot zero slash sixteen\b','10.0.0.0/16'),(r'\bten dot zero dot zero dot zero slash twenty four\b','10.0.0.0/24'),(r'\bten dot zero dot one dot zero slash twenty four\b','10.0.1.0/24'),(r'\bzero dot zero dot zero dot zero slash zero\b','0.0.0.0/0'),
(r'\bslash twenty four\b','/24'),(r'\bfour four three\b','443'),(r'\bsixty five thousand\b','65000'),(r'\bone hundred\b','100'),(r'\btwo hundred fifty one\b','251'),(r'\btwo hundred fifty six\b','256'),(r'\blab two oh nine\b','lab209')]
t=open(sys.argv[1]).read()
for a,b in R: t=re.sub(a,b,t)
open(sys.argv[2],'w').write(t)
