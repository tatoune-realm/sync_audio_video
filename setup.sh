#!/bin/bash

echo "Creation of virtual environment"
# virtualenv -p python3.11 venv
virtualenv -p python3 venv # Il faut comme ca pour qu'il marche avec debian #TODO

echo "Activation of virtual environment"
source venv/bin/activate

echo "Install requirements"
pip install -r requirements.txt

echo "Upgrade pip"
pip install --upgrade pip

echo "Give execution rights to the scripts"
chmod +x synch_audio_video.sh
