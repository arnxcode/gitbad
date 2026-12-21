#!/bin/bash

until [[ $love == "yes" ]]
do
  echo "Do you love Arnold? (yes or no)"
  read love
done
echo "Great! He loves you too!"
