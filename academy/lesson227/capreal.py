import re,sys
R=[(r'\b([Ll])esson two twenty seven\b',r'\1esson 227'),(r'\b([Ll])esson two twenty eight\b',r'\1esson 228'),(r'\b([Ll])esson two twenty six\b',r'\1esson 226'),
(r'\b[Oo]pen S S L\b','OpenSSL'),(r'\b[Ee]ngine X\b','nginx'),(r'\bT L S\b','TLS'),(r'\bM C thirty one\b','MC31'),(r'\bobjectives seven and eight\b','objectives 7 and 8'),
(r'\bshop dot lab dot local\b','shop.lab.local'),(r'\bCheck end\b','checkend'),(r'\bcheck end\b','checkend'),(r'\bdetect secrets\b','detect-secrets'),(r'\bGit Hub\b','GitHub'),(r'\bC I\b','CI'),
(r'\bdash t\b','-t'),(r'\bone thousand\b','1000'),(r'\beight thousand eighty\b','8080'),(r'\bversion one\b','version 1'),(r'\bC A\b','CA'),(r'\bpem\b','PEM')]
t=open(sys.argv[1]).read()
for a,b in R: t=re.sub(a,b,t)
open(sys.argv[2],'w').write(t)
