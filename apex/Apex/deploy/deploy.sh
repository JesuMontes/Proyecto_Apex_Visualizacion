#!/bin/bash
set -e
cd /home/ubuntu
if [ -d apex ]; then git -C apex pull; else git clone https://github.com/JesuMontes/Proyecto_Apex_Visualizacion.git apex; fi
cd apex/apex/Apex
python3 -m venv venv
venv/bin/pip install -q --upgrade pip
venv/bin/pip install -q -r requirements.txt
if [ -f /home/ubuntu/server.env ]; then install -m 600 /home/ubuntu/server.env .env; fi
rm -f /home/ubuntu/server.env
venv/bin/python manage.py collectstatic --noinput | tail -1
chmod 755 /home/ubuntu
sudo cp deploy/apex.service /etc/systemd/system/apex.service
sudo cp deploy/apex.nginx /etc/nginx/sites-available/apex
sudo ln -sf /etc/nginx/sites-available/apex /etc/nginx/sites-enabled/apex
sudo rm -f /etc/nginx/sites-enabled/default
sudo nginx -t
sudo systemctl daemon-reload
sudo systemctl enable --now apex
sudo systemctl restart apex nginx
sleep 3
systemctl is-active apex nginx
curl -s -o /dev/null -w "local: %{http_code}\n" http://127.0.0.1/
