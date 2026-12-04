import re,sys
R=[(r'\bM C twenty seven\b','MC27'),(r'\bS S D\b','SSD'),(r'\bH D D\b','HDD'),(r'\bG Z R S\b','GZRS'),(r'\bG R S\b','GRS'),(r'\bZ R S\b','ZRS'),(r'\bL R S\b','LRS'),
(r'\bV Ems\b','VMs'),(r'\bV Ms\b','VMs'),(r'\bV M\b','VM'),(r'\bC P U\b','CPU'),(r'\bS S H\b','SSH'),(r'\bA P I\b','API'),(r'\bI D\b','ID'),
(r'\bEast U S\b','East US'),(r'\bWest U S three\b','West US 3'),(r'\bStorage V two\b','StorageV2'),(r'\bdollar logs\b','$logs'),(r'\bdemo dash files\b','demo-files'),
(r'\bFree F one\b','Free F1'),(r'\bBasic B one\b','Basic B1'),(r'\bF one\b','F1'),(r'\bB one\b','B1'),(r'\bx sixty four\b','x64'),(r'\bArm sixty four\b','Arm64'),
(r'\bUbuntu Server twenty four oh four\b','Ubuntu Server 24.04'),(r'\btwelve dollars\b','$12'),(r'\bzero dollars\b','$0'),(r'\bD N S\b','DNS'),(r'\bT L S\b','TLS'),(r'\bC I D R\b','CIDR'),
(r'\blab two zero five\b','lab205'),(r'\bdot net\b','.NET'),(r'\bdot azure websites dot net\b','.azurewebsites.net')]
t=open(sys.argv[1]).read()
for a,b in R: t=re.sub(a,b,t)
open(sys.argv[2],'w').write(t)
