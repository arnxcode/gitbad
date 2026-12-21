

for x in $(cat cities.txt);
do
  weather=$(curl -s https://wttr.in/$x?format=3)
  echo "Weather for: $weather"
done
