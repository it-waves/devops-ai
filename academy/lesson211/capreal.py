import re,sys
R=[(r'\bA W S\b','AWS'),(r'\bM C twenty eight\b','MC28'),(r'\bI A M\b','IAM'),(r'\bA P I\b','API'),(r'\bA R N\b','ARN'),(r'\bK M S\b','KMS'),(r'\bS S M\b','SSM'),(r'\bJ S O N\b','JSON'),(r'\bE C two\b','EC2'),(r'\bS T S\b','STS'),(r'\bS A M L\b','SAML'),(r'\bD N S\b','DNS'),(r'\bS three\b','S3'),(r'\bs three\b','S3'),
(r'\blab two eleven read reports\b','lab211-reports'),(r'\bpolicy lab two eleven read reports\b','policy-lab211-read-reports'),(r'\brole lab two eleven app\b','role-lab211-app'),(r'\blab two eleven reports\b','lab211-reports'),(r'\blab two eleven\b','lab211'),(r'\bslash lab211 slash db dash password\b','/lab211/db-password'),(r'\be c two dot amazonaws dot com\b','ec2.amazonaws.com'),(r'\bslash a w s slash s s m\b','alias/aws/ssm'),(r'\bs three Get Object\b','s3:GetObject'),(r'\bGet Object\b','GetObject'),(r'\bAdministrator Access\b','AdministratorAccess'),(r'\bSecure String\b','SecureString'),(r'\bsts assume role\b','sts:AssumeRole'),(r'\bS T S assume role\b','sts:AssumeRole')]
t=open(sys.argv[1]).read()
for a,b in R: t=re.sub(a,b,t)
open(sys.argv[2],'w').write(t)
