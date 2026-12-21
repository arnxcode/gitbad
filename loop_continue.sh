

echo "Going up!"
sleep 1

for x in {1..12};
do
  if [[ $x == 10 ]]; then
     continue
  fi
  echo "Floor $x"
  sleep 2
done
