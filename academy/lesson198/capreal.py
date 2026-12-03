import re,sys
R=[(r'\bI A M\b','IAM'),(r'\bE C two\b','EC2'),(r'\bS three\b','S3'),(r'\bM F A\b','MFA'),(r'\bS S H\b','SSH'),(r'\bA W S\b','AWS'),(r'\bA P I\b','API'),(r'\blab one ninety eight dash budget\b','lab198-budget'),(r'\bone ninety eight\b','198'),(r'\bit dash waves, slash devops dash a i\b','it-waves/devops-ai'),(r'\bA W S cloud shell\b','AWS CloudShell'),(r'\bcloud shell\b','CloudShell'),(r'\bone dollar fifty three\b','$1.53'),(r'\bt four g nano\b','t4g.nano'),(r'\bM C twenty five\b','MC25'),(r'\bnat gateways\b','NAT gateways'),(r'\bgit hub\b','GitHub')]
t=open(sys.argv[1]).read()
for a,b in R: t=re.sub(a,b,t)
open(sys.argv[2],'w').write(t)
