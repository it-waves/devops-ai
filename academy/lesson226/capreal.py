import re,sys
R=[(r'\b([Ll])esson two twenty six\b',r'\1esson 226'),(r'\b([Ll])esson two twenty seven\b',r'\1esson 227'),(r'\b([Ll])esson two twenty five\b',r'\1esson 225'),
(r'\bslash cloudcart, slash lab, slash D B password\b','/cloudcart/lab/db_password'),(r'\bSecure String\b','SecureString'),(r'\bre key\b','rekey'),(r'\bA W S\b','AWS'),(r'\bGit Hub\b','GitHub'),(r'\bC I\b','CI'),
(r'\bK M S\b','KMS'),(r'\bM C thirty one\b','MC31'),(r'\bD B password\b','database password'),(r'\bAnsible Vault\b','Ansible Vault'),(r'\bobjectives five and six\b','objectives 5 and 6')]
t=open(sys.argv[1]).read()
for a,b in R: t=re.sub(a,b,t)
open(sys.argv[2],'w').write(t)
