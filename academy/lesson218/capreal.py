import re,sys
R=[(r'\bA W S S three bucket versioning\b','aws_s3_bucket_versioning'),(r'\bT F underscore var underscore db underscore password\b','TF_VAR_db_password'),(r'\benv underscore name\b','env_name'),(r'\bvar dot env underscore name\b','var.env_name'),(r'\bvar dot env\b','var.env'),(r'\bmain dot T F\b','main.tf'),(r'\bterraform fmt dash check\b','terraform fmt -check'),(r'\bT F vars\b','tfvars'),(r'\bdevops dash A I\b','devops-ai'),(r'\bit dash waves\b','it-waves'),(r'\bLesson two eighteen\b','Lesson 218'),(r'\blab two eighteen\b','lab218'),(r'\bM C twenty nine\b','MC29'),(r'\bA W S\b','AWS'),(r'\bS three\b','S3'),(r'\bI D\b','ID'),(r'\bA P I\b','API'),(r'\bI A M\b','IAM')]
t=open(sys.argv[1]).read()
for a,b in R: t=re.sub(a,b,t)
open(sys.argv[2],'w').write(t)
