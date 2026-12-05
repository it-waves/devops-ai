import re,sys
R=[(r'\bLesson two nineteen\b','Lesson 219'),(r'\bansible dash inventory\b','ansible-inventory'),(r'\bAnsible dash inventory\b','ansible-inventory'),(r'\bdash dash graph\b','--graph'),(r'\bdash dash host\b','--host'),(r'\bS S H keygen\b','ssh-keygen'),(r'\bauthorized keys\b','authorized_keys'),(r'\bdot S S H\b','.ssh'),(r'\bansible dot C F G\b','ansible.cfg'),(r'\bAnsible underscore distribution\b','ansible_distribution'),(r'\bAnsible dash\b','Ansible'),(r'\bnode one\b','node1'),(r'\bNode one\b','Node1'),(r'\bnode two\b','node2'),(r'\bNode two\b','Node2'),(r'\bdash m command\b','-m command'),(r'\bdash m\b','-m'),(r'\bdash a\b','-a'),(r'\bdash i\b','-i'),(r'\bM C thirty\b','MC30'),(r'\bI N I\b','INI'),(r'\bY A M L\b','YAML'),(r'\bS S H\b','SSH'),(r'\bH I\b','HI'),(r'\bwho am I\b','whoami')]
t=open(sys.argv[1]).read()
for a,b in R: t=re.sub(a,b,t)
open(sys.argv[2],'w').write(t)
