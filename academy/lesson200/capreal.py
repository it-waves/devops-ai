import re,sys
R=[(r'\bI A M\b','IAM'),(r'\bV P Cs\b','VPCs'),(r"\bV P C\b","VPC"),(r"\blesson 201\b","lesson 201"),(r'\bE C two\b','EC2'),(r'\bS three\b','S3'),(r'\bM F A\b','MFA'),(r'\bS S H\b','SSH'),(r'\bA W S\b','AWS'),(r'\bA P I\b','API'),(r'\bnat gateway\b','NAT gateway'),(r'\bnat gateways\b','NAT gateways'),(r'\bM C twenty six\b','MC26'),(r"\btwo hundred\b","200"),(r"\bE B S\b","EBS"),(r"\bA M Is\b","AMIs"),(r"\bA M I\b","AMI"),(r"\bK M S\b","KMS"),(r"\bg p three\b","gp3"),(r"\bI O P S\b","IOPS"),(r"\bJ S O N\b","JSON"),(r"\bC P U\b","CPU"),(r"\bD N S\b","DNS")]
t=open(sys.argv[1]).read()
for a,b in R: t=re.sub(a,b,t)
open(sys.argv[2],'w').write(t)
