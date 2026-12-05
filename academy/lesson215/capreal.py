import re,sys
R=[(r'\bterraform dot T F state\b','terraform.tfstate'),(r'\bdot terraform\b','.terraform'),(r'\bJ S O N\b','JSON'),(r'\bmain dot T F\b','main.tf'),(r'\brandom pet dot suffix dot I D\b','random_pet.suffix.id'),(r'\bvar dot shop name\b','var.shop_name'),(r'\bshop name\b','shop_name'),(r'\bshop nam\b','shop_nam'),(r'\bshop X\b','shopx'),(r'\bterraform\b','terraform'),(r'\bH C L\b','HCL'),(r'\bM C twenty nine\b','MC29'),(r'\bTerraform I A C\b','Terraform IaC'),
(r'\bH T T P S\b','HTTPS'),(r'\bS S O\b','SSO'),(r'\bsingle sign on\b','single sign-on'),(r'\bS S H\b','SSH'),(r'\bV P C\b','VPC'),(r'\bA W S\b','AWS'),(r'\bI A M\b','IAM'),(r'\bA P I\b','API'),(r'\bD N S\b','DNS'),(r'\bS three\b','S3'),(r'\bC L I\b','CLI'),(r'\bI D\b','ID')]
t=open(sys.argv[1]).read()
for a,b in R: t=re.sub(a,b,t)
open(sys.argv[2],'w').write(t)
