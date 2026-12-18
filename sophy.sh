echo "I want to confirm if you love me as much as i do.
Pick:
1. I DO
2. I MISS YOU
3. YESSSSS SO MUCH"















read -r -p "Whats your name??  " name

sleep 2

if [[ $name == "Sophia" || $name == "Sophie" ]]; then
       echo "Just know I LOVE YOU"
else
       echo "I dont know you!!"
       exit 1
fi

sleep 4
echo ""

truth=$(( $RANDOM % 2 ))

echo "If you love me, pick a number?? "

read number

if [[ $truth == $number && 8 > 7 ]]; then
       echo "I won,so $name yo my Girl now. Yay"
else
       echo "Now $name, you kiss me!!"
fi

sleep 6
echo ""

echo "Sophia, the truth I LOVE YOU SO MUCH and I want you say it too"
echo ""
echo "Pick a number 0-9 below "
read number

truth=$(( $RANDOM % 10 ))

if [[ $truth == $number || $number == "I LOVE YOU" ]]; then
       echo "Yes, again. I knew you LOVED me deeply"
else
       echo "Whatever, I still love you whole, $name my LOVE"
fi

sleep 3
echo ""
echo "I wanna hug you 10000 times so much, $name"
echo ""
sleep 9
echo ""
echo "Anyway just know, My Love for YOU is inevitable"


