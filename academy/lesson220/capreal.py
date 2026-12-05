import re,sys
R=[(r'\bLesson two twenty\b','Lesson 220'),(r'\bansible dash playbook\b','ansible-playbook'),(r'\bAnsible dash playbook\b','ansible-playbook'),(r'\bdash dash syntax check\b','--syntax-check'),(r'\bdash dash check\b','--check'),(r'\bdash dash diff\b','--diff'),(r'\bapp underscore dir\b','app_dir'),(r'\bApp underscore dir\b','App_dir'),(r'\bgroup variables\b','group_vars'),(r'\bdash e\b','-e'),(r'\bDash e\b','-e'),(r'\bJinja two\b','Jinja2'),(r'\bdot j two\b','.j2'),(r'\bnode one\b','node1'),(r'\bNode one\b','Node1'),(r'\bnode two\b','node2'),(r'\bNode two\b','Node2'),(r'\bM C thirty\b','MC30'),(r'\bY A M L\b','YAML'),(r'\bS S H\b','SSH'),(r'\bnine thousand ninety\b','9090'),(r'\beight thousand eighty\b','8080')]
t=open(sys.argv[1]).read()
for a,b in R: t=re.sub(a,b,t)
open(sys.argv[2],'w').write(t)
