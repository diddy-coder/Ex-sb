@echo off

echo Installing Python modules...
python -m pip install --upgrade pip
python -m pip uninstall discord discord.py
python -m pip install discord.py==1.7.3
python -m pip install requests
python -m pip install tls-client
python -m pip install websockets
python -m pip install aiohttp
python -m pip install colorama
Python -m pip install aiofiles
echo installed
pause
