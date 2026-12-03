import re,sys
R=[(r'\bI A M\b','IAM'),(r'\bV P Cs\b','VPCs'),(r'\bV P C\b','VPC'),(r'\bE C two\b','EC2'),(r'\bS three\b','S3'),(r'\bjay son\b','JSON'),(r'\bA R N\b','ARN'),(r'\bM F A\b','MFA'),(r'\bsam el\b','SAML'),(r'\bH T T P S\b','HTTPS'),(r'\bS S H\b','SSH'),(r'\bN A C L\b','NACL'),(r'\bnetwork A C L\b','network ACL'),(r'\ba nack\b','a NACL'),(r'\bcider block\b','CIDR block'),(r'\bnat gateway\b','NAT gateway'),(r'\bone seventy two dot thirty one dot zero dot zero, slash sixteen\b','172.31.0.0/16'),(r'\bzero dot zero dot zero dot zero, slash zero\b','0.0.0.0/0'),(r'\bdemo reader, one nine seven\b','demo-reader-l197'),(r'\bmain R T\b','main-RT'),(r'\bmain VPC\b','mainVPC'),(r'\bFour four three\b|\bfour four three\b','443'),(r'\bGet star\b','Get*'),(r'\bList star\b','List*'),(r'\bDescribe star\b','Describe*')]
t=open(sys.argv[1]).read()
for a,b in R: t=re.sub(a,b,t)
open(sys.argv[2],'w').write(t)
