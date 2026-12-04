import re,sys
R=[(r'\bR B A C\b','RBAC'),(r'\bN S Gs\b','NSGs'),(r'\bN S G\b','NSG'),(r'\bV Nets\b','VNets'),(r'\bV Net\b','VNet'),(r'\bC I D R\b','CIDR'),(r'\bM C twenty seven\b','MC27'),(r'\bI P\b','IP'),(r'\bI A M\b','IAM'),(r'\bS S H\b','SSH'),(r'\bR D P\b','RDP'),(r'\bH T T P S\b','HTTPS'),(r'\bA P I\b','API'),(r'\bV Ms\b','VMs'),
(r'\bten dot zero dot zero dot zero, slash sixteen\b','10.0.0.0/16'),(r'\bten dot zero dot zero dot zero, slash twenty four\b','10.0.0.0/24'),(r'\bten dot zero dot zero dot zero,\s*slash sixteen\b','10.0.0.0/16'),
(r'\bsixty five thousand five hundred thirty six\b','65,536'),(r'\bsixty five thousand\b','65,000'),(r'\btwo hundred fifty six\b','256'),(r'\bfour four three\b','443'),(r'\beight zero eight zero\b','8080'),(r'\bslash sixteen\b','/16'),(r'\bslash twenty four\b','/24'),(r'\bA Zs?\b','AZ')]
R+=[(r'\bCI D R\b','CIDR'),(r'\bten dot zero dot zero dot zero\b','10.0.0.0'),(r'\bsixty five thousand five hundred thirty six\b','65,536'),(r'\bfive hundred thirty six\b','536'),(r'\bthousand\b','thousand')]
t=open(sys.argv[1]).read()
for a,b in R: t=re.sub(a,b,t)
open(sys.argv[2],'w').write(t)
