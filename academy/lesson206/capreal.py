import re,sys
R=[(r'\bM C twenty seven\b','MC27'),(r'\bH T T P S\b','HTTPS'),(r'\bH T T P\b','HTTP'),(r'\bD N S\b','DNS'),(r'\bT L S\b','TLS'),(r'\bS S L\b','SSL'),(r'\bA C R\b','ACR'),(r'\bU R L\b','URL'),
(r'\bI P\b','IP'),(r'\bI D\b','ID'),(r'\bC P U\b','CPU'),(r'\bW A F\b','WAF'),(r'\bT X T\b','TXT'),(r'\bC name\b','CNAME'),(r'\bA P I\b','API'),(r'\bV Ems\b','VMs'),
(r'\bWest U S two\b','West US 2'),(r'\bStandard V two\b','Standard V2'),(r'\bdot azure c r dot i o\b','.azurecr.io'),(r'\bC D N\b','CDN')]
t=open(sys.argv[1]).read()
for a,b in R: t=re.sub(a,b,t)
open(sys.argv[2],'w').write(t)
