import re,sys
R=[(r'\bI A M\b','IAM'),(r'\bV P Cs\b','VPCs'),(r'\bV P C\b','VPC'),(r'\bE C two\b','EC2'),(r'\bS three\b','S3'),(r'\bM F A\b','MFA'),(r'\bS S H\b','SSH'),(r'\bA W S\b','AWS'),(r'\bA P I\b','API'),(r'\bnat gateway\b','NAT gateway'),(r'\bnat gateways\b','NAT gateways'),(r'\bM C twenty six\b','MC26'),(r'\bone ninety nine\b','199')]
t=open(sys.argv[1]).read()
for a,b in R: t=re.sub(a,b,t)
open(sys.argv[2],'w').write(t)
