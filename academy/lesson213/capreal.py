import re,sys
R=[(r'\bdevops dash A I\b','devops-ai'),(r'\bit dash waves\b','it-waves'),(r'\blab two thirteen\b','lab213'),(r'\bS three get object\b','s3:GetObject'),(r'\bport four forty three\b','port 443'),(r'\bA C Els\b','ACLs'),(r'\bM C twenty nine\b','MC29'),(r'\bgateway endpoint\b','gateway endpoint'),(r'\bshop dot lab two twelve dot test\b','shop.lab212.test'),(r'\bother dot lab two twelve dot test\b','other.lab212.test'),(r'\blab two twelve web S G\b','lab212-web-sg'),(r'\bI G W lab two twelve\b','igw-lab212'),(r'\bV P C lab two twelve\b','vpc-lab212'),(r'\blab two twelve shop\b','lab212 shop'),(r'\blab two twelve\b','lab212'),
(r'\bten dot thirty dot zero dot zero slash sixteen\b','10.30.0.0/16'),(r'\bzero dot zero dot zero dot zero slash zero\b','0.0.0.0/0'),(r'\beighty eighty\b','8080'),(r'\bport twenty two\b','port 22'),(r'\beighty and four forty three\b','80 and 443'),(r'\bT L S one point three\b','TLS 1.3'),(r'\b[Ee]rror sixty\b','error 60'),(r'\bError six\b','Error 6'),(r'\bError seven\b','Error 7'),
(r'\b[Oo]pen S S L ess client\b','openssl s_client'),(r'\bopen S S L\b','openssl'),(r'\bN S lookup\b','nslookup'),(r'\bnetwork A C L\b','network ACL'),
(r'\bH T T P S\b','HTTPS'),(r'\bH T T P\b','HTTP'),(r'\bT L S\b','TLS'),(r'\bS S H\b','SSH'),(r'\bV P C\b','VPC'),(r'\bI P\b','IP'),(r'\bC I D R\b','CIDR'),(r'\bI G W\b','IGW'),
(r'\bA W S\b','AWS'),(r'\bM C twenty eight\b','MC28'),(r'\bI A M\b','IAM'),(r'\bA P I\b','API'),(r'\bD N S\b','DNS'),(r'\bS three\b','S3'),(r'\bAdministrator Access\b','AdministratorAccess')]
t=open(sys.argv[1]).read()
for a,b in R: t=re.sub(a,b,t)
open(sys.argv[2],'w').write(t)
