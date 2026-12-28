curl -s -o /dev/null --max-time 3 http://localhost:8123/ || (cd /home/user/ravin-ferma/game/www && setsid nohup python3 -m http.server 8123 >/dev/null 2>&1 & sleep 1)
