

read -r -p "What website? " target

while true
do
  if ping -q -c 2 -W 1 $target > /dev/null; then
     echo "You're up"
     break
  else
     echo "$target is down"
  fi
done
