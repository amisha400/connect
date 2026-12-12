#!/bin/bash

NAME="Amisha"
AGE=21
DATE=$(date +%Y-%m-%d)

echo "name: $NAME, AGE: $AGE"
echo "date: $DATE"

echo -n "enter name:"
read USER_NAME
echo "welcome, $USER_NAME"
