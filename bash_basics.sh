#!/data/data/com.termux/files/usr/bin/bash
# bash_basics.sh - a beginner tour of Bash
# Run it with: bash bash_basics.sh

# 1. PRINTING
echo "Hello! Welcome to Bash."
echo "Today is: $(date +%A)"      # $(...) runs a command and uses its output

# 2. VARIABLES (no spaces around =)
name="friend"
age=20
echo "Name: $name, Age: $age"

# 3. USER INPUT
read -p "What is your name? " name
echo "Nice to meet you, $name!"

# 4. MATH
a=10
b=3
echo "$a + $b = $((a + b))"
echo "$a * $b = $((a * b))"
echo "$a / $b = $((a / b))"       # whole numbers only
echo "$a % $b = $((a % b))"       # remainder

# 5. IF / ELSE
read -p "Enter a number: " num
if [ "$num" -gt 10 ]; then
  echo "$num is bigger than 10"
elif [ "$num" -eq 10 ]; then
  echo "$num is exactly 10"
else
  echo "$num is smaller than 10"
fi

# 6. COMPARING TEXT
if [ "$name" = "Sophy" ]; then
  echo "Hi Sophy!"
else
  echo "You are not Sophy."
fi

# 7. CHECKING FILES
if [ -f "bash_basics.sh" ]; then
  echo "This script file exists."
fi
if [ -d "$HOME" ]; then
  echo "Home folder exists."
fi

# 8. LOOPS
echo "For loop:"
for i in 1 2 3; do
  echo "  Number $i"
done

echo "Counting loop:"
for ((i = 1; i <= 5; i++)); do
  echo "  Count $i"
done

echo "While loop:"
count=1
while [ "$count" -le 3 ]; do
  echo "  Round $count"
  count=$((count + 1))
done

# 9. ARRAYS (lists)
fruits=("apple" "banana" "mango")
echo "First fruit: ${fruits[0]}"
echo "All fruits: ${fruits[@]}"
echo "How many: ${#fruits[@]}"
for fruit in "${fruits[@]}"; do
  echo "  I like $fruit"
done

# 10. CASE (a neat menu)
read -p "Pick a color (red/blue): " color
case "$color" in
  red)  echo "Red is warm." ;;
  blue) echo "Blue is calm." ;;
  *)    echo "I don't know that color." ;;
esac

# 11. FUNCTIONS
greet() {
  echo "Hello, $1!"               # $1 is the first argument
}

add() {
  local total=$(($1 + $2))        # local keeps the variable inside
  echo "$total"
}

is_even() {
  if [ $(($1 % 2)) -eq 0 ]; then
    return 0                      # 0 means success/true
  else
    return 1                      # anything else means false
  fi
}

greet "Termux"
result=$(add 4 5)
echo "4 + 5 = $result"

if is_even 8; then
  echo "8 is even"
fi

# 12. WRITING AND READING FILES
echo "line one" > demo.txt        # > creates/overwrites
echo "line two" >> demo.txt       # >> adds to the end
echo "Contents of demo.txt:"
cat demo.txt

echo "Reading line by line:"
while read -r line; do
  echo "  -> $line"
done < demo.txt

rm demo.txt                       # clean up

# 13. EXIT CODES
ls /folder/that/does/not/exist 2>/dev/null
echo "Exit code of that command: $?"   # non-zero means it failed

echo "All done! You just used the main parts of Bash."
