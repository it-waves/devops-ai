import re,sys
R=[(r'\bA W S\b','AWS'),(r'\bM C twenty eight\b','MC28'),(r'\bH T T P S\b','HTTPS'),(r'\bH T T P\b','HTTP'),(r'\bT L S\b','TLS'),(r'\bS S L\b','SSL'),(r'\bA L B\b','ALB'),(r'\bN L B\b','NLB'),(r'\bA C M\b','ACM'),(r'\bV P C\b','VPC'),(r'\bA P I\b','API'),(r'\bT C P\b','TCP'),(r'\bU D P\b','UDP'),(r'\bN A T\b','NAT'),(r'\bD N S\b','DNS'),(r'\bI A M\b','IAM'),(r'\bO K\b','OK'),(r'\bD B\b','DB'),(r'\bC A\b','CA'),(r'\bM T L S\b','mTLS'),
(r'\bten dot twenty dot zero dot zero slash sixteen\b','10.20.0.0/16'),(r'\bS three\b','S3'),(r'\bfour four three\b','443'),(r'\bport eighty\b','port 80'),(r'\blab two ten\b','lab210'),(r'\bshop dot lab two ten dot test\b','shop.lab210.test'),(r'\bcom dot amazonaws dot us east one dot S3\b','com.amazonaws.us-east-1.s3'),(r'\bT L S one point three\b','TLS 1.3'),(r'\bTLS one point three\b','TLS 1.3'),(r'\bopen S S L\b','openssl'),(r'\bV P C lab210\b','vpc-lab210'),(r'\bVPC lab210\b','vpc-lab210')]
t=open(sys.argv[1]).read()
for a,b in R: t=re.sub(a,b,t)
open(sys.argv[2],'w').write(t)
