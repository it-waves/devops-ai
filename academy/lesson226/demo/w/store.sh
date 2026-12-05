#!/bin/sh
# tiny lab secret store: versions + audit log (fake lab values only)
D=./store; mkdir -p $D
log(){ echo "$(date -u +%H:%M:%S) $1 $2 id=$3" >> audit.log; }
fp(){ printf %s "$1" | sha256sum | cut -c1-8; }
case $1 in
 put) n=$(ls $D | grep -c '^v'); n=$((n+1)); printf %s "$2" > $D/v$n; echo "stored version $n  fingerprint $(fp "$2")"; log "$USER" put "$(fp "$2")";;
 check) for f in $D/v*; do :; done
   cur=$(ls $D | grep '^v' | sort -V | tail -1); prev=$(ls $D | grep '^v' | sort -V | tail -2 | head -1)
   if [ "$2" = "$(cat $D/$cur)" ]; then echo "ACCEPTED  current ($cur)"; log app accepted "$(fp "$2")";
   elif [ -f $D/revoked ] && grep -qx "$(fp "$2")" $D/revoked; then echo "REJECTED  revoked"; log app rejected-revoked "$(fp "$2")";
   elif [ "$cur" != "$prev" ] && [ "$2" = "$(cat $D/$prev)" ]; then echo "ACCEPTED  previous ($prev) - grace window"; log app accepted-previous "$(fp "$2")";
   else echo "REJECTED  unknown"; log app rejected "$(fp "$2")"; fi;;
 revoke) fp "$2" >> $D/revoked; echo "revoked $(fp "$2")"; log "$USER" revoke "$(fp "$2")";;
 retire) cur=$(ls $D | grep '^v' | sort -V | tail -1); for f in $D/v*; do [ "$(basename $f)" != "$cur" ] && fp "$(cat $f)" >> $D/revoked; done; echo "old versions retired"; log "$USER" retire-old -;;
esac
