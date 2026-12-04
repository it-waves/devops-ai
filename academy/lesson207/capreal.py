import re,sys
R=[(r'\bM C twenty seven\b','MC27'),(r'\bK Q L\b','KQL'),(r'\bA R M\b','ARM'),(r'\bR B A C\b','RBAC'),(r'\bJason\b','JSON'),(r'\bI D\b','ID'),(r'\bI P\b','IP'),(r'\bU R L\b','URL'),(r'\bA P I\b','API'),(r'\bC P U\b','CPU'),(r'\bV Ems\b','VMs'),(r'\bI A M\b','IAM'),
(r'\bEast U S\b','East US'),(r'\bWest U S two\b','West US 2'),(r'\bStandard L R S\b','Standard_LRS'),
(r'\bkv, lab two oh seven, demo, seven q four\b','kv-lab207-demo-7q4'),(r'\bi d, lab two oh seven, app\b','id-lab207-app'),(r'\blaw, lab two oh seven, demo\b','law-lab207-demo'),(r'\bdb password\b','db-password'),(r'\baudit to workspace\b','audit-to-workspace')]
t=open(sys.argv[1]).read()
for a,b in R: t=re.sub(a,b,t)
open(sys.argv[2],'w').write(t)
