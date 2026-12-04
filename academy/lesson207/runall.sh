cd /home/claude/academy && for s in hook plan monitor mondemo kv kvdemo ident iddemo logs logdemo iac iacdemo bicep deploy cleanup cleandemo mist recap; do echo $s; done | xargs -P 3 -I{} sh -c 'python3 common/pipe.py lesson207 scene {} > lesson207/build_{}.log 2>&1'
python3 common/pipe.py lesson207 av > lesson207/av.log 2>&1
echo done > lesson207/ALLDONE
